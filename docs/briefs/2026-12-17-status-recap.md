# Beersheba Technologies: where we stand

Status recap, 17 December 2026. For discussion between the founders. EUDR applies to large and medium EU importers in **13 days** (30 December 2026).

## 1. What we have

**The platform is built and live** at bunnabridge.pro.et, on demo data:

- **Compliance:** farmers and plots with GPS boundaries, consent, the seven export gates, and the due diligence evidence package.
- **Field and origin work:** an offline field app in English, Amharic and Afaan Oromo; cherry intake and cooperatives.
- **Trade and quality:** marketplace, offers, contracts, shipments and payments; quality cupping, lab results and blind cupping panels.
- **Marketplace extras:** Beersheba Select auctions, EU stock, the Learn hub, and the roastery module.
- **Accounts:** all nine account types.

**Partner showcase pages are live:**

- Ethiopian Airlines × Eset (two versions);
- Naflet Coffee, with a hotel version for Ethiopian Skylight Hotel and AU Submission Day, QR table cards, and the Merry Anaerobic lot passport.

Orders from these pages arrive in the admin under Market → Leads, and an alert email goes out for each one (the email worker was fixed on 17 December).

**Plans are written:** farmer registration readiness, the Guji Hambela pilot, workspaces and subscriptions, and the server move with forest map data.

## 2. What we do not have yet

- **No real farmers, plots or lots.** Everything shown is demo data.
- **The forest data is not loaded on the live server.** The deforestation check, our core EUDR promise, cannot run on real plots yet. This is the biggest gap.
- **No connection to ECTA's registry or the EU's TRACES-NT system.** We prepare the evidence; filing it is still manual.
- **SMS receipts to farmers are built but switched off.** No SMS provider has been chosen.
- **IoT roaster monitoring and the emissions calculator do not exist.** They appear in the deck but were never built.
- **The server is too small and shared:** the disk is about 94% full and memory is tight. A full disk already stopped order alert emails once.
- **Not yet settled:**
  - **Data law:** a lawyer's view on hosting farmers' personal data abroad (Proclamation 1321/2024);
  - **Data controller registration** with the Ethiopian Communications Authority;
  - **A pilot partner:** a washing station and an exporter.

## 3. Abeni's concept note and pitch deck

**Strong:**

- The positioning: "the neutral bridge that feeds ECTA's registry and TRACES-NT, not a competitor".
- A clear 100-farmer pilot in Hambela and Bensa, the seven gates explained well, and the unit pricing ($1.50–2.00 per bag, $12–14.50 per mapped plot). Good material for partners and funders.

**Must fix before sending to anyone:**

| Issue | Fix |
|---|---|
| "Verified via ESA Sentinel-2" | We use Hansen/UMD forest-loss data and the EU's JRC 2020 forest map. Say that. |
| IoT roaster telemetry and −35% CO2 shown as a feature | Mark it clearly as roadmap, or remove it |
| "Sync with ECTA CMIMS / TRACES-NT" | Write "evidence prepared for…"; no connection exists yet. Also confirm the registry's real name: it is "CMIMS" in the documents and "ECTMS" in our platform. |
| SCA 88.5 on the passport | Remove unless there is a real cupping record |
| Exchange rate 125 birr per dollar | The platform uses 160.92. At 160.92, 215,000 birr is about $1,336, not $1,720. |
| Pilot budget | Missing phones (about 60,000–75,000 birr for 4–5 Android phones), accommodation and meals, printing, a community meeting |
| "19 days to EUDR" | Now 13 |
| beersheba.et listed as our website | It does not resolve on the internet today: confirm we actually own it (see section 5) |

## 4. The most crucial next steps

**This week**

1. **Choose one real pilot partner:** a washing station in Hambela or Bensa, plus the exporter that buys from it. Everything else depends on this.
2. **Fix the deck and concept note** using the table above. Credibility with EU buyers and funders depends on every claim being checkable.
3. **AU Submission Day:**
   - print and test the QR cards;
   - agree who handles hotel orders (Bean Kaffa pickups, deliveries to rooms);
   - get Naflet's prices for the four sizes.
4. **Buy the domain** (section 5).

**Next two weeks**

5. **Get a bigger server of our own** (4 cores, 16 GB memory, 200–250 GB storage). First decide where it is: an Ethiopian data centre, or EU with a lawyer's OK. Then move the platform (about one hour of downtime) and load the forest data for Hambela and Bensa.
6. **Map the first real plots,** for example Naflet's Buku Sayisa farms. That turns the Naflet passport card from "in progress" into a real, verified result: the strongest sales demo we could have.
7. **Data protection:** start the Ethiopian Communications Authority registration, and get farmer consent forms in Afaan Oromo and Amharic.

**Before scaling**

8. **Pick an SMS provider,** and confirm ECTA's registry format with ECTA.
9. **Payments:** how clients pay (invoice, Telebirr, Chapa), and what the subscription plans and prices are.

**Decisions for both founders together:**

- the pilot partner;
- where the server is hosted;
- the domain;
- the pilot budget (with equipment);
- who handles orders from the showcase pages.

## 5. Domain name

**Current situation:**

- **bunnabridge.pro.et:** what we use now. It works, but it does not say "Beersheba" and `.pro.et` is less memorable.
- **beersheba.et:** listed in the deck, but it does not resolve on the internet today. Either we own it and it is not set up, or it is not registered yet. Check first.
- **beersheba.com:** taken since 1998, and **beershebacoffee.com** is also taken.
- **Search competition:** "Beersheba" is also a city in Israel, so a plain search for the name will show the city first.

**A registry check on 17 December found these not registered** (confirm at a registrar before buying, as some may be premium-priced):

| Domain | Fit | Comment |
|---|---|---|
| **beersheba.coffee** | Best brand fit | Says exactly what we are; memorable on QR cards and bags |
| **beersheba.tech** | Company name | Matches "Beersheba Technologies" |
| **beershebatech.com** | Safe .com | Good for email (name@beershebatech.com) and trust with EU buyers |
| **beersheba.africa** | Pan-African story | Fits the AU Submission Day and "all of Africa" message |
| **getbeersheba.com** | Product-style .com | A common pattern for software products |
| **beersheba.app**, **beersheba.global**, **beersheba.earth** | Alternatives | Less strong for us |

**Recommendation:**

1. **beersheba.et:** secure it through Ethio Telecom if we do not already own it. A local `.et` address builds trust with ECTA, ministries and cooperatives, and fits the data-residency story.
2. **beersheba.coffee** as the main public brand address, for story pages and QR codes (for example beersheba.coffee/naflet).
3. **beershebatech.com** for company email and as an international fallback, since some EU buyers trust `.com` most.

Point them all at the same platform, and keep bunnabridge.pro.et working so existing links and QR codes do not break.

Rough cost: each name usually costs about $10–60 a year. `.coffee` and `.tech` are at the higher end, and some short names are priced as premium. `.et` pricing comes from Ethio Telecom.
