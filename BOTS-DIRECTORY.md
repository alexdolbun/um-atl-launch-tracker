# Bot identity & the Cloudflare verified-bots directory

Target: [radar.cloudflare.com/bots/directory](https://radar.cloudflare.com/bots/directory) (Cloudflare Radar).

## What that directory actually is

It is a **curated list of verified bots** (crawlers, AI agents, feed fetchers, search engines) that Cloudflare can vouch for, not a ranked leaderboard. There is no "top 100" to optimize into and no self-serve listing by editing a website. A bot operator submits an identity through **BotBase** in the Cloudflare dashboard; Cloudflare verifies it either by **IP-range validation** or by **Web Bot Auth** (an HTTP Message Signatures key published at a well-known URL) and then lists it.

So the part we control is the identity evidence. That part is done and live for both products.

## Our bot identities

| Field | Value |
| --- | --- |
| Agent id / `kid` | `um-atl-bot-2026-12` |
| Key | Ed25519, public JWK `x = iQHEhWaYvn7hmpn80X1HJlPR_i4alGUoDS-4a1dIZyg` |
| Private key | never in a repo or in this workspace; held as the Zo secret `WEB_BOT_AUTH_PRIVATE_JWK` |
| ATL bot | `ATLScoutBot/1.0 (+https://arctictradelanes.com/bots.json)` |
| UM bot | `UMRadarBot/1.0 (+https://unicornsmap.com/bots.json)` |
| Purpose | Read publicly served pages, sitemaps, `llms.txt` and machine-readable feeds for the ArcticTradeLanes / $UM-Radar GIS OSINT indexes. Respects `robots.txt`, auth and rate limits. |

## Live verification endpoints (checked 2026-12-07)

| URL | Status | Content |
| --- | --- | --- |
| https://arctictradelanes.com/.well-known/http-message-signatures-directory | 200 `application/json` | `{"keys":[{"kty":"OKP","crv":"Ed25519","x":"iQHEhWaYvn7hmpn80X1HJlPR_i4alGUoDS-4a1dIZyg","kid":"um-atl-bot-2026-12","use":"sig","alg":"Ed25519"}]}` |
| https://unicornsmap.com/.well-known/http-message-signatures-directory | 200 `application/json` | same key set |
| https://arctictradelanes.com/bots.json | 200 `application/json` | operator, contact, both bot entries, key directory |
| https://unicornsmap.com/bots.json | 200 `application/json` | operator, contact, UM bot entry, key directory |
| https://arctictradelanes.com/llms.txt | 200 | machine-readable site summary |
| https://unicornsmap.com/llms.txt | 200 | machine-readable site summary |

`robots.txt` on ATL points crawlers at both the bot identity and `llms.txt`.

## BotBase submission (operator action, Cloudflare dashboard)

1. Open the Cloudflare dashboard for the account that owns `unicornsmap.com` and `arctictradelanes.com`.
2. Go to **BotBase** (Manage Account → Bots, or the Bots section of the account) and add a verified bot.
3. Fill in: bot name (`ATLScoutBot`, `UMRadarBot`), owner `Aleksei Dolgikh (alexdolbun)`, category *AI Crawler / Agent*, user agent strings above, and verification method **Web Bot Auth**.
4. Point the key-directory field at `https://unicornsmap.com/.well-known/http-message-signatures-directory` (and the ATL twin).
5. Submit for review. Cloudflare decides on listing and timing; nothing on our side can force it.

Exact dashboard labels change; follow what the form shows. What is already proven is the identity material the form asks for.

## Marketing-side use

These bot cards are also useful outside Cloudflare: they are the identity block any AI crawler allow-list, partner feed or agent directory can read. Keep `bots.json` and the key directory in sync with the launch-tracker entries whenever the key rotates.
