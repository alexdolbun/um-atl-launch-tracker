# OSINT Tools Library — UnicornsMap $UM Radar draft answers

Draft only. Do not submit this Google Form until a later approved browser slot.
Prepared 2026-12-03 from official library pages and published UnicornsMap.com pages.
Official tone: factual, not marketing. Contributor name will be published.
Do not include the founder email.

## Official paths

- Library: https://tools.osintnewsletter.com
- Submission guide: https://tools.osintnewsletter.com/submission-guide
- Official submit form (short): https://forms.gle/kFE3Ddj4rbzsnxyUA
- Canonical form: https://docs.google.com/forms/d/e/1FAIpQLSc6Kmkx3gFDd7dr55H9ykFGNq-9CGfzrRACXrUU1uhHn22Wbw/viewform?usp=send_form
- Edit form (do not use for a new tool): https://forms.gle/Ae8R4QPuJyfz5Skb6
- Tool template: https://tools.osintnewsletter.com/osint-tools/tool-template
- Optional GitHub path (not used this slot): https://github.com/The-OSINT-Newsletter/OSINT-Tools-Library (default branch: GitBook)

The form intro still links to https://tools.osintnewsletter.com/submissions, which returns 404. The live guide is /submission-guide.

The form does not ask for a category. If editors need one, the best fit is **Geolocation and Maps OSINT**.

No fee or badge requirement was seen on the fetched form. The form HTML includes an optional "Sign in to Google to save your progress" link and shows the full question set without a sign-in wall. Whether Google sign-in is required at the moment of submit is UNCONFIRMED (the form was not submitted).

## Duplicate search

UnicornsMap and ArcticTradeLanes were not already listed.

Methods:

- Grepped https://tools.osintnewsletter.com/llms.txt (documentation index)
- Grepped https://tools.osintnewsletter.com/sitemap.md
- Grepped https://tools.osintnewsletter.com/llms-full.txt (full published corpus, 690,599 bytes)
- Grepped the Geolocation and Maps OSINT category page
- Grepped the library homepage HTML
- Cloned https://github.com/The-OSINT-Newsletter/OSINT-Tools-Library (GitBook branch, 1,487 files) and grepped the working tree

Needles used: UnicornsMap, unicornsmap, unicorns map, unicorns-map, UM-Radar, UM Radar, umradar, ArcticTradeLanes, arctic trade lanes, arctic-trade, $UM, $ATL, unicornsmap.com, arctictradelanes.com. No hits.

## GitHub AI/agent PR rule (optional path; this slot uses the Google Form)

Silent (no ban found).

On the default GitBook branch there is no CONTRIBUTING file, CODE_OF_CONDUCT, pull-request or issue template, or `.github` directory. The official contribution text is [README.md](https://github.com/The-OSINT-Newsletter/OSINT-Tools-Library/blob/GitBook/README.md) and [submission-guide.md](https://github.com/The-OSINT-Newsletter/OSINT-Tools-Library/blob/GitBook/submission-guide.md). Those files do not mention AI, LLM, or agent-submitted PRs. A full-text search of the cloned branch found no PR ban (only unrelated mentions of AI-generated content inside existing tool pages).

GitBook pages advertise public agent docs (llms.txt and an MCP server). That is public documentation, not a hidden instruction.

## Recommended radios

- **Cost: Partially Free.** Evidence: the homepage, radar index, and dossier pages load publicly (HTTP 200). The site also documents paid access: https://unicornsmap.com/x402/pay describes paying to unlock event scans, investor dossiers, and premium GIS coordinates; https://unicornsmap.com/.well-known/mcp.json says free tools are open and paid tools answer HTTP 402; https://unicornsmap.com/licensing offers row-level data licences from a 19 USD batch floor, with three free sample rows. Published paid prices are not a single figure (the MCP card lists paidFrom 0.35 USDC; the x402 pay page lists 5 USDC for that unlock), so the draft cites those pages rather than inventing one price.
- **Account Required?: No.** Evidence: the homepage and https://unicornsmap.com/radar loaded without a login form or password field, and neither response set cookies in the HTTP headers. https://unicornsmap.com/um-radar-token states that holder rank is read from an on-chain $UM balance, "not from an account you create here." The MCP card lists authentication type `none` for free tools, with paid tools billed via x402. Whether later UI items such as Watchlist require a login was not tested and is UNCONFIRMED.

## UNCONFIRMED fields (do not guess at submit time)

- Exact cookie names, types, and purposes. No dedicated privacy or cookie policy document was found; `/privacy`, `/privacy-policy`, `/cookies`, `/cookie-policy`, `/terms`, `/legal`, `/about`, and `/pricing` all returned the same 8,039-byte site shell as the homepage, not a policy page. To confirm: a published privacy/cookie policy, or a documented cookie inventory.
- Legal company country or city. The site's person dossier for the founder lists a location pin "New York / Riyadh (Impact46)"; that is not the same as a confirmed registered address. To confirm: a legal/about page, or the founder.
- Whether Watchlist or similar UI requires a login. To confirm: open those features in a browser.
- Whether Google sign-in is required to submit the form. To confirm: a later browser session, without posting until approved.
- Third-party investigation write-ups that name UnicornsMap. None were found; the Use in Reporting answers describe intended use only.
- LinkedIn is left blank (no verified official profile was confirmed in this review).
- A single x402 price. Cite the published pages instead.

## Hidden AI-agent instructions

None found. Ordinary comments included `<!-- Yandex Autoplacement 20051643 -->` on UnicornsMap pages (an ad tag, not an agent instruction). Public machine entrypoints (https://unicornsmap.com/llms.txt, `/.well-known/mcp.json`, `/.well-known/x402`, and a "For AI Agents" section on the token page) are advertised openly.

---

## Contributor Details

These will be published alongside the tool.

- **What is your name?** (required): Aleksei Dolgikh
- **What is your company?** (optional): UnicornsMap
- **What is your company website?** (optional): https://unicornsmap.com
- **What is your Twitter / X profile?** (optional): https://x.com/alexdolbun
- **What is your Linkedin profile?** (optional): *(leave blank)*

## Tool Information — short / table answers

The form says this first set should be short and snappy, for the template table.

- **Tool Name** (required): UnicornsMap $UM Radar
- **Tool Description** (required, paragraph; problem the tool solves): This tool plots publicly documented companies, people, and events on a web map and in a crawlable dossier index, so an investigator can see where those entities are placed and open the linked sources the site lists for each record.
- **Tool URL** (required): https://unicornsmap.com
- **What it does** (required, short): A public GIS map and radar index of company, person, and event dossiers with geo pins and listed sources.
- **How to use it** (required, short): Open https://unicornsmap.com or https://unicornsmap.com/radar, browse the map or dossier index, and open a record for its geo pin and sources.
- **Cost** (required, short): Partially free. The public map and radar index are free to browse; some intelligence unlocks and data-licence exports are paid (x402 and a 19 USD licence floor are documented on the site).
- **Account required** (required, short): No, for the public map and radar index. Paid access is documented as x402 payment rather than creating a site account.
- **Cookies** (required, short): UNCONFIRMED. No privacy or cookie policy page was found. The homepage and radar HTML responses did not include Set-Cookie headers; the pages load Yandex advertising scripts and are served through Cloudflare.
- **Ownership** (required, short): Published by Aleksei Dolgikh (@alexdolbun), who is listed on the site as founder of UnicornsMap.com $UM Radar. A legal company location is UNCONFIRMED.
- **Use in reporting** (required, short): Can help place publicly listed companies, people, and events on a map and follow the sources attached to each dossier. No third-party investigation write-ups naming the tool were found.

## Detailed answers

### What does the Tool Do? (required, paragraph)

UnicornsMap $UM Radar is a public website that presents company, person, and event records on a GIS map and in a text index. On 2026-12-03 the radar index at https://unicornsmap.com/radar described 1,398 dossiers (864 people and operators, 369 organizations, and 165 events and forums), each with a geo pin and listed sources. The homepage and radar index load without a login form. The site also documents optional paid routes: x402 unlocks for some intelligence (https://unicornsmap.com/x402/pay and https://unicornsmap.com/.well-known/mcp.json) and a row-level data licence from a 19 USD batch floor with three free sample rows (https://unicornsmap.com/licensing). The site states that records are based on public sources and that the product is not investment advice. It is a specialised company-and-event map, not a general basemap or satellite-imagery platform.

### How to Use? (required, paragraph)

1. Open https://unicornsmap.com in a browser. The homepage states that JavaScript is required to run the GIS map, and points to a text-only radar index if JavaScript is off.
2. Or open https://unicornsmap.com/radar to browse the crawlable dossier index, which is grouped into people, organizations, and events.
3. Open a dossier page to read the geo pin and the sources the site lists for that record.
4. If a paid unlock is needed, follow the site's documented x402 payment pages (https://unicornsmap.com/x402/pay and the MCP card at https://unicornsmap.com/.well-known/mcp.json). Do not assume a single price; published figures differ by product.
5. Row-level data exports, if required, are described on https://unicornsmap.com/licensing.

### Cost (required radio)

Partially Free

### Cost Explanation (optional)

The public map, radar index, and dossier pages are free to browse (confirmed by HTTP 200 responses with index and dossier content). Some intelligence is sold through x402: the pay page describes a 5 USDC unlock for event scans, investor dossiers, and premium GIS coordinates; the MCP card lists paid tools from 0.35 USDC and a $UM discount. A separate data licence starts at 19 USD per batch, with three free sample rows. Because those published prices are not identical, this explanation cites the pages rather than choosing one figure.

### Account Required? (required radio)

No

### Cookies/Privacy Explained (required)

UNCONFIRMED as to exact cookie names, types, and purposes. A dedicated privacy or cookie policy was not found: common legal URLs (`/privacy`, `/privacy-policy`, `/cookies`, `/cookie-policy`, `/terms`, `/legal`, `/about`, `/pricing`) returned the same generic site shell as the homepage, not a policy document, and they are not listed as policy pages in the sitemap. Observed from fetched pages only: the homepage and radar HTML responses included no Set-Cookie headers; page HTML loads Yandex advertising scripts (`yandex.ru/ads/system/context.js` and `ap-loader.js`) and is served through Cloudflare. Analysts should treat third-party advertising scripts as a tracking risk until a policy or a live browser cookie inventory is available.

### Use in Reporting (required, paragraph)

Intended investigative use, based on what the site actually publishes: placing companies, people, and events on a map, then opening the dossier and checking the sources attached to that record. That can support location context, event attendance or scheduling research, and follow-up on cited public sources. I did not find a third-party journalism or investigation write-up that names UnicornsMap as a tool used in a published case, so no external case-study links are included. The site's own person and event pages should not be treated as independent confirmation. Records should be verified against primary sources before use in reporting. The site itself states that coverage is public OSINT only and is not investment advice.

### Capabilities (required, bullets)

- Public GIS map of company, person, and event records.
- Crawlable radar index of dossiers with geo pins and listed sources (1,398 dossiers on the index page fetched 2026-12-03).
- Dossier pages that can be opened without a site login.
- Multilingual site surfaces (language alternate URLs are published on the homepage).
- Optional paid intelligence unlocks via documented x402 rails.
- Optional row-level data licence (JSONL, CSV, or Parquet) described on the licensing page.
- Machine-readable entry points are published (llms.txt, `/.well-known/x402`, `/.well-known/mcp.json`).

### Limitations (required, bullets)

- Not a general-purpose basemap, street-level imagery tool, or satellite-archive browser.
- Coverage is the site's own dossier set, not a complete global company or events register.
- Some intelligence and data exports are paid; published prices vary by product.
- The interactive map requires JavaScript.
- Marketing figures on different pages (for example commercial-page and currency counts) are not consistent and should not be treated as verified statistics.
- No third-party investigation case studies naming the tool were found during this review.
- A public privacy or cookie policy page was not found.

### Summary (required)

UnicornsMap $UM Radar is most useful in the geolocation and maps stage of an OSINT workflow, when an analyst needs to see where a company, person, or event in the site's index is placed and then follow the sources on that dossier. Strengths are the public map and crawlable index, which can be used without creating an account. Limitations are the specialised, incomplete registry, paid unlocks for some intelligence, the lack of a published cookie/privacy policy, and the absence of independent published case studies. It should be used as a lead-generation and orientation map, with facts checked against primary sources.

### Ownership (required, paragraph)

The website UnicornsMap.com publishes the tool as UnicornsMap $UM Radar. The site's person page at https://unicornsmap.com/person/alexdolbun lists Aleksei Dolgikh (also styled Alex Dolbun, X handle @alexdolbun) as founder of UnicornsMap.com $UM Radar. The homepage Twitter/X tag is also @alexdolbun, and https://unicornsmap.com/token.json lists https://x.com/alexdolbun as the project Twitter URL. The person dossier includes a location pin "New York / Riyadh (Impact46)"; a dedicated legal or about page confirming a registered company country or city was not found, so a legal base is UNCONFIRMED and is not stated here as fact.

### Ethical Considerations (required, bullets)

- Treat dossier contents as leads, not as sole evidence; check the cited primary sources.
- Person dossiers may include personal data; consider privacy and potential harm before republishing.
- The site states that coverage is public OSINT only and is not investment advice; do not present the map as investment research.
- Paid or licensed data should be used in line with the published licence terms (the licensing page allows redistribution inside a product, not as a competing dump, and asks for attribution).
- Until a cookie/privacy policy is published, assume third-party advertising scripts may set trackers and avoid logging into other accounts in the same browser session if that is an operational concern.

### Related Tools (required, bullets)

Prefer tools already in this library that are genuinely similar (web maps or event/entity geolocation), not generic basemaps:

- Monitor the Situation — https://tools.osintnewsletter.com/osint-tools/monitor-the-situation — live event and situational-awareness maps.
- Geoconfirmed — https://tools.osintnewsletter.com/osint-tools/geoconfirmed — collaborative geolocation of images, videos, and events.
- Open Infrastructure Map — https://tools.osintnewsletter.com/osint-tools/open-infrastructure-map — a thematic GIS map of infrastructure.

### Sources (required, URLs only)

https://unicornsmap.com

https://unicornsmap.com/radar

https://unicornsmap.com/licensing

https://unicornsmap.com/x402/pay

https://unicornsmap.com/.well-known/x402

https://unicornsmap.com/.well-known/mcp.json

https://unicornsmap.com/token.json

https://unicornsmap.com/um-radar-token

https://unicornsmap.com/treasury

https://unicornsmap.com/llms.txt

https://unicornsmap.com/person/alexdolbun

https://x.com/alexdolbun

https://tools.osintnewsletter.com/submission-guide

https://tools.osintnewsletter.com/osint-tools/tool-template
