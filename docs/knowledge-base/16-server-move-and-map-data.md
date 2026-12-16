# 16 — Moving to a bigger server, and bringing in the forest map data

Plan written 2026-12-16. Two jobs that depend on each other: the forest map data needs disk space
the current server does not have.

## Why move

- The current server is **shared with other projects** and its disk was **94% full (4.6 GB free of
  75 GB)** on 2026-11-18. A full disk already stopped the email worker once.
- Memory is tight too (about 750 MB free, swap almost full, 2026-12-16).
- The forest data (below) needs several GB to tens of GB, plus room to grow, back up and process.
- A server of our own removes the "never touch the other projects" limits and the risk of their
  load slowing Beersheba down.

## Decisions for the founder (before anything is bought)

| # | Decision | Notes |
|---|---|---|
| 1 | **Where the server is** | Farmer personal data falls under Proclamation 1321/2024 (limits on sending personal data abroad). Options: an Ethiopian data centre, or Germany/EU with a lawyer's sign-off. Decide before real farmers are registered. |
| 2 | **Provider and size** | Recommended size below. Check the provider can reach Docker Hub and GitHub container registry: the Telecloud attempt failed because it could not. |
| 3 | **Budget** | Roughly EUR 25–45 per month for the recommended size at European providers (confirm current prices); Ethiopian providers to be quoted. |
| 4 | **Off-server backups** | A second place for nightly copies (object storage or a second small server). Today backups sit on the same disk. |
| 5 | **Domain** | Keep bunnabridge.pro.et. Decide whether beersheba.et (named in the deck) points here too. |

## Recommended server

- **4 vCPU, 16 GB RAM, 200–250 GB NVMe SSD**, Ubuntu 24.04, used only by Beersheba.
- Why that much disk (estimates, to be confirmed while processing):

| Item | Space |
|---|---|
| Docker images, app, logs | about 10 GB |
| Database without forest data, plus uploads | under 2 GB today, growing with photos and consent forms |
| Forest data in the database, pilot woredas only | about 1–2 GB |
| Forest data in the database, all coffee zones | about 10–40 GB (the EU 2020 map is 10 m resolution, so very detailed) |
| Raw map files while processing | about 5–20 GB, deleted afterwards |
| 14 days of backups | grows with the database; plan 30–60 GB once forest data is in |

## Part 1 — The move (about 30–60 minutes of downtime)

What moves: the code (from GitHub), the **settings files** (`.envs/.server/.django` and `.postgres`:
passwords, admin address, email settings), the **database**, the **uploaded files**
(`/opt/beersheba/media`), and the nginx site and certificate (recreated on the new server).

**Day 0 — prepare**
1. Buy the server; give Claude its IP. Lower the DNS TTL of bunnabridge.pro.et to 300 seconds.
2. On the new server: `check.sh`, then `install-docker.sh` (deploy kit, as before).
3. Clone the repository to `/opt/beersheba/app` on the working branch.
4. Copy the two settings files from the old server into the same place on the new one
   (server to server, never printed). `setup.sh` keeps existing settings, so the database password,
   secret key, admin address and email settings carry over unchanged.
5. Run `setup.sh` with the new server's IP (test mode on port 8090): it builds and starts an
   empty copy.

**Day 1 — move the data**
6. Announce a short maintenance window.
7. Old server: `backup.sh` (fresh database dump and uploads archive), then stop the Beersheba
   containers so nothing changes after the copy.
8. Copy the newest `db-*.dump` and `media-*.tar.gz` to the new server.
9. New server: `restore.sh` (to be written, see below) restores the database and uploads, runs the
   migrations and restarts.
10. Test on `http://<new IP>:8090`: admin login, a lot page, the Bensa story page, the three demo
    pages, one test order (it must appear under Market → Leads and send its alert email).
11. Point the DNS A record of bunnabridge.pro.et to the new IP; when it resolves, run `nginx.sh`
    with the domain (HTTPS certificate), then `frontend.sh` and `backup.sh --install`.
12. Check `status.sh`, the email worker (`celeryworker` Up), and the live pages.

**After**
13. Watch for 48 hours. Keep the old copy stopped but intact for two weeks as a fallback.
14. Then remove only Beersheba's folders and containers from the old server (and the retired
    `/root/bunna-bridge` if confirmed unused). Nothing of the other projects is touched.

## Part 2 — Forest map data

Two public datasets, the ones the platform already checks against:

| Dataset | What it tells us | Resolution | Licence |
|---|---|---|---|
| Hansen / Global Forest Change (University of Maryland), version covering 2001–2024 | Where tree cover was lost, and in which year | 30 m | CC BY 4.0 |
| JRC Global Forest Cover 2020 (EU) | Where there was forest on 31 Dec 2020, the EUDR cut-off | 10 m | Free reuse with attribution |

Note: the deck says "ESA Sentinel-2". The platform uses the two datasets above; the deck should say so.

**How the data gets in**
1. Download the tiles covering Ethiopia (4 tiles of 10° × 10° for Hansen, the matching JRC tiles).
2. Cut them to the **coffee areas** using official woreda boundaries (OCHA administrative
   boundaries for Ethiopia), not the whole country.
3. Keep only what matters: Hansen loss in 2021 or later (after the EUDR cut-off), and JRC forest.
4. Turn the pixels into map shapes, simplify slightly, save as GeoPackage files.
5. Load with the existing commands: `load_deforestation_data` (forest loss) and
   `load_forest_baseline --tile <area> --recheck` (2020 forest), which also re-checks every plot.

Processing runs in a throw-away GDAL container on the new server (nothing installed on the server
itself), one area at a time, and deletes the raw tiles when done.

**Order of areas**
- **A. Pilot woredas first:** Hambela Wamena (Guji) and Bensa (Sidama). Small; needed before the pilot.
- **B. All main coffee zones:** Sidama, Gedeo, Guji, West Arsi, Jimma, Kaffa, Bench Sheko, Sheka,
  Ilu Aba Bora, Bale, West and East Hararghe (list to confirm with the founder).
- **C. Whole country:** only if a client needs it.
- **Yearly:** Hansen publishes a new year each spring; re-run area by area.

**Code Claude writes for this**
- `scripts/forest_baseline/`: the preparation script and a step-by-step README. The loaders refer to
  this README, but it does not exist yet.
- A clear status in the admin: which areas have forest data loaded, and when.
- Later, if the polygons get too large: check plots straight against the map files on disk instead
  of storing polygons in the database. This is a code change, not needed for the pilot.

## What Claude prepares before the move

1. `deploy/server/restore.sh`: restore a database dump and uploads archive, migrate, restart.
2. `deploy/server/move.sh`: copy settings, the latest dump and the uploads from the old server to
   the new one in one step.
3. A test of the full backup → restore cycle on a local copy, so the move is not the first time it runs.
4. The forest data scripts and README above.
5. Updates to `deploy/server/README.md` for the new server.

## Timeline

| Day | Work |
|---|---|
| 0 | Decisions 1–4; buy the server; Claude writes restore and move scripts and tests them |
| 1 | New server set up and tested on its IP |
| 2 | The move (Part 1, steps 6–12), at a quiet hour |
| 2–3 | Forest data for the pilot woredas (Part 2, area A); `recheck_plots` |
| Week 2 | Forest data for all coffee zones (area B); off-server backups running |

## Risks

| Risk | Response |
|---|---|
| Provider cannot reach Docker Hub or GitHub registries | Test with `install-docker.sh` and a test pull on day 0, before paying for a longer term |
| Data residency rules | Decide location first (decision 1) |
| Something missing after the move | Old copy kept intact for two weeks; DNS can point back within minutes |
| Forest data larger than expected | Start with area A; measure; then size area B |
| HTTPS certificate fails | DNS must resolve to the new IP first; `nginx.sh` checks this and rolls back on failure |
