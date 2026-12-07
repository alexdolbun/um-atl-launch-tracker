# OSINT Tools Library — ArcticTradeLanes $ATL draft answers

Draft for the official Google Form, prepared 2026-12-08 from pages fetched the same day.
Tone: factual, not marketing. Contributor name will be published. Do not include the founder email.
Do not use the edit form (https://forms.gle/Ae8R4QPuJyfz5Skb6) for a new tool.

Submit form: https://forms.gle/kFE3Ddj4rbzsnxyUA
Canonical: https://docs.google.com/forms/d/e/1FAIpQLSc6Kmkx3gFDd7dr55H9ykFGNq-9CGfzrRACXrUU1uhHn22Wbw/viewform

## Checks on 2026-12-08

- Duplicate search: grepped https://tools.osintnewsletter.com/llms-full.txt for ArcticTradeLanes and Arctic Trade Lanes. No hits.
- Hidden AI-agent instructions: none found in the form HTML or the submission guide.
- Homepage and atlas HTML responses: no Set-Cookie header. Served through Cloudflare. Homepage loads Yandex advertising scripts (context.js and ap-loader.js).
- Policy URLs /privacy, /privacy-policy, /cookies, /cookie-policy, /terms, /legal, /about: each returned the site's "Page not found" page.
- No password field and no sign-in or log-in link on the homepage or the Arctic economic atlas page.
- Ownership: the public GitHub README of International-Arctic/Arctic-Trade-Lanes says "Owner: Aleksei Dolgikh (@alexdolbun)". A legal company country or city is not stated on the site or in that README.

## Contributor Details

- What is your name? (required): Aleksei Dolgikh
- What is your company? (optional): ArcticTradeLanes
- What is your company website? (optional): https://arctictradelanes.com
- What is your Twitter / X profile? (optional): https://x.com/alexdolbun
- What is your Linkedin profile? (optional): leave blank

## Tool Information — short answers

- Tool Name (required): ArcticTradeLanes $ATL
- Tool Description (required): This tool maps publicly documented Arctic ports, shipping lanes, programmes, shipyards and related infrastructure on a polar-projection GIS atlas, so an investigator can see where those features are placed and follow the sources the site names for them.
- Tool URL (required): https://arctictradelanes.com
- What it does (required, short): A public Arctic GIS OSINT atlas of ports, lanes, programmes, shipyards, cities and fleets for the Northern Sea Route and the Polar Silk Road.
- How to use it (required, short): Open https://arctictradelanes.com, browse the atlas layers, and download the live GeoJSON or manifest for the mapped records.
- Cost (required, short): Partially free. The atlas, GeoJSON and CSV downloads are free to use; route intelligence is 5 USDC per run over x402, with a free tier of 10 runs per day per IP, and an enterprise corridor feed is listed at 49 USD per month.
- Account required (required, short): No, for the public atlas and downloads. No login form was seen on the homepage or the atlas page.
- Cookies (required, short): No published privacy or cookie policy was found at the time of submission. The homepage and atlas HTML responses set no cookies in HTTP headers; the pages load third-party advertising scripts and are served through Cloudflare.
- Ownership (required, short): The project GitHub README lists Aleksei Dolgikh (@alexdolbun) as owner. A legal company location is not stated on the site.
- Use in reporting (required, short): Can help place Arctic ports, shipping lanes and related infrastructure on a map and follow the sources named for them. No third-party investigation write-ups naming the tool were found.

## Detailed answers

### What does the Tool Do? (required)

ArcticTradeLanes.com is a public website that presents an Arctic GIS OSINT atlas of ports, shipping lanes, cities, shipyards, programmes, industry sites, tankers, icebreakers and rescue assets for the Northern Sea Route and the Polar Silk Road. The site describes the map as using polar projection EPSG:3996 and publishes a live GeoJSON file and a manifest. The atlas manifest generated on 2026-12-07 lists 155 ports, 27 lanes, 714 programmes, 69 shipyards, 111 industry sites, 103 cities, 55 icebreakers, 51 tankers, 10 airports, 14 rail features and 7 rescue assets. The pricing page says "Free atlas access stays free" and lists atlas access, covering the GeoJSON layers, manifest, ports and facilities CSV, and polar map, at 0. Paid products are listed separately: route intelligence at 5 USDC per run over x402, with a free tier of 10 runs per day per IP, and an enterprise corridor feed at 49 USD per month. The same page says the $ATL token is not minted. The homepage includes an open companies registry built from Wikidata and states that a listing is not an endorsement. It is a specialised Arctic infrastructure and trade-corridor atlas, not a live AIS vessel-tracking service.

### How to Use? (required)

1. Open https://arctictradelanes.com in a browser.
2. Browse the atlas sections linked from the homepage, such as ports, shipping lanes, programmes, shipyards and icebreakers, or open https://arctictradelanes.com/arctic-economic-atlas.
3. Download the live GeoJSON at https://arctictradelanes.com/atlas/atlas.geojson or read the manifest at https://arctictradelanes.com/atlas/atlas.manifest.json. Ports and industrial-facility CSV files are also linked from the site's llms.txt.
4. For route intelligence, see https://arctictradelanes.com/pricing, which lists 5 USDC per run over x402 and a free tier of 10 runs per day per IP.

### Cost (required radio)

Partially Free

### Cost Explanation (optional)

The pricing page says free atlas access stays free and lists atlas access at 0 for the GeoJSON layers, manifest, ports and facilities CSV, and the polar map. Route intelligence is 5 USDC per run, with a free tier of 10 runs per day per IP. An enterprise corridor feed is listed at 49 USD per month. The same page says the $ATL token is not minted and there is no contract address to buy.

### Account Required? (required radio)

No

### Cookies/Privacy Explained (required)

No published privacy or cookie policy was found at the time of submission. The paths /privacy, /privacy-policy, /cookies, /cookie-policy, /terms, /legal and /about each returned the site's "Page not found" page. The homepage and atlas HTML responses included no Set-Cookie headers. The homepage loads Yandex advertising scripts and is served through Cloudflare.

### Use in Reporting (required)

Intended use, based on what the site publishes: place Arctic ports, shipping lanes, programmes and related infrastructure on a polar map, then follow the sources the site names for those records. The homepage cites the Centre for High North Logistics, via gCaptain, for 104 confirmed Northern Sea Route transit voyages by 30 September 2026, and says cargo estimates come from AIS (MarineTraffic by Kpler). Those are citations on the site, not evidence that a published investigation used this atlas. No third-party investigation write-up naming ArcticTradeLanes was found. Records should be checked against primary sources before use in reporting.

### Capabilities (required, bullets)

- Public polar-projection atlas (EPSG:3996) of Arctic ports, shipping lanes, programmes, shipyards, cities, industry sites, tankers, icebreakers, airports, rail and rescue assets.
- Downloadable GeoJSON and manifest, plus ports and industrial-facilities CSV files.
- An open companies registry built from Wikidata; the homepage states that a listing is not an endorsement.
- Localised pages, including Russian, Chinese, Japanese and Korean copies of the main pages listed in the site's llms.txt.
- Documented route intelligence sold per run over x402, with a free tier of 10 runs per day per IP.
- Open-source code and dataset repositories on GitHub under the International-Arctic organisation.

### Limitations (required, bullets)

- Not a live AIS vessel-tracking map.
- Coverage is the site's own atlas, not a complete register of Arctic activity.
- Some route intelligence and the enterprise corridor feed are paid.
- The $ATL token is described on the pricing page as not minted.
- No published privacy or cookie policy was found.
- No third-party investigation case studies naming the tool were found.

### Summary (required)

ArcticTradeLanes $ATL is most useful in the transport and geolocation stages of an OSINT workflow, when an analyst needs to see where an Arctic port, shipping lane or related infrastructure feature is placed and then follow the sources the site names. Strengths are the public polar atlas and the downloadable GeoJSON, manifest and CSV files, which can be used without creating an account. Limitations are the specialised coverage, paid route-intelligence runs beyond a small free daily tier, the lack of a published cookie or privacy policy, and the absence of independent published case studies. It should be used as an orientation map, with facts checked against primary sources.

### Ownership (required)

The website ArcticTradeLanes.com publishes the atlas. The public README of the GitHub repository https://github.com/International-Arctic/Arctic-Trade-Lanes lists Aleksei Dolgikh (@alexdolbun) as owner, with the organisation International-Arctic. A legal company country or city is not stated on the site or in that README.

### Ethical Considerations (required, bullets)

- Treat atlas records as leads, not as sole evidence; check the cited primary sources.
- The homepage states that a listing in the companies registry is not an endorsement.
- The homepage says people cards carry a named source and that no net-worth figures are published there; do not add wealth claims the site does not make.
- Third-party advertising scripts are loaded on the homepage.

### Related Tools (required, bullets)

- MarineTraffic — https://tools.osintnewsletter.com/osint-tools/marinetraffic — vessel tracking from AIS data.
- VesselFinder — https://tools.osintnewsletter.com/osint-tools/vesselfinder — vessel positions, voyages and port calls.
- Maritime Database — https://tools.osintnewsletter.com/osint-tools/maritime-database — a maritime vessel database.
- Open Infrastructure Map — https://tools.osintnewsletter.com/osint-tools/open-infrastructure-map — a thematic map of infrastructure.

### Sources (required, URLs only)

https://arctictradelanes.com

https://arctictradelanes.com/pricing

https://arctictradelanes.com/arctic-economic-atlas

https://arctictradelanes.com/llms.txt

https://arctictradelanes.com/atlas/atlas.manifest.json

https://arctictradelanes.com/atlas/atlas.geojson

https://github.com/International-Arctic/Arctic-Trade-Lanes

https://tools.osintnewsletter.com/submission-guide

https://tools.osintnewsletter.com/osint-tools/tool-template
