# UM / ATL launch directory tracker

A ranked list of startup launch and backlink directories, plus a running record of submissions for two products:

- [UnicornsMap $UM Radar](https://unicornsmap.com)
- [ArcticTradeLanes $ATL](https://arctictradelanes.com)

This repository is the public tracker. It records where each product stands, what each site requires (badges, queues, payments, approvals, accounts), and the confirmation or listing links once a filing exists. It does not authorize payment or badge placement; those wait for an explicit go-ahead.

The bot identity used for the Cloudflare verified-bots directory (Web Bot Auth keys, `bots.json`, BotBase steps) is documented in [BOTS-DIRECTORY.md](BOTS-DIRECTORY.md).

The full table lives in [TRACKER.md](TRACKER.md). The machine-readable source is [data/directories.csv](data/directories.csv). A reusable public list, without our private submission statuses, is in [PUBLIC-DIRECTORIES.md](PUBLIC-DIRECTORIES.md). Submission copy is in [submission-kit.md](submission-kit.md). Regenerate the markdown table and the counts below with `python3 render_tracker.py`, and the public list with `python3 render_public_directories.py`.

## The products

**UnicornsMap $UM Radar** — [unicornsmap.com](https://unicornsmap.com)

- Tagline: Agentic GIS radar for unicorns and events
- One-line description: Agentic GIS Radar for unicorns, OSINT to GIS, multi-currency, real-time mapping of unicorns and events.

**ArcticTradeLanes $ATL** — [arctictradelanes.com](https://arctictradelanes.com)

- Tagline: Arctic GIS OSINT atlas for trade and lanes
- One-line description: Arctic trade corridor intelligence, Northern Sea Route, Polar Silk Road, live atlas and machine-payable APIs via x402 USDC.

Longer descriptions, tags, pricing notes, and asset checklists are in the submission kit. Product facts are taken only from the live sites and the agreed one-line descriptions.

## Status today

<!-- STATUS_COUNTS:START -->
**282 directories** in the current ranked list.

| Status | Count |
| --- | ---: |
| listed | 10 |
| queued | 4 |
| in review | 33 |
| pending-user | 43 |
| badge-required | 33 |
| paid-only | 15 |
| dead | 1 |
| not started | 104 |
| candidate | 31 |
| blocked-site | 5 |
| skipped | 3 |
| **Total** | **282** |
<!-- STATUS_COUNTS:END -->

## How the list is ranked

The CSV is already in ranked order. Rank 1 is the first row. Ranking weighs, in combination:

1. **Relevance** — topical fit for a GIS / OSINT / maps / startup-intelligence product (`fits_UM`, `fits_ATL`, and the site category). A site can be an excellent fit for one product and a weak fit for the other.
2. **Domain Rating** — figures recorded from Launchscaler (Ahrefs, typically labelled DR4 in the notes) and from AgentLaunch 2026 tables, or marked `unknown` when neither source had a number.
3. **Traffic potential** — monthly visit estimates from those same 2026 tables when available.
4. **Link type** — dofollow, nofollow, conditional (for example, dofollow only after a score threshold or for a paid tier), or unknown pending a live listing.
5. **Cost and friction** — free listings ahead of paid-only options; badge requirements, account rules, queue length, and whether the submit path still works are noted rather than hidden.

High-traffic general launch sites therefore sit near the top, followed by other directories, then topical GIS, OSINT, shipping, and token lists. A high Domain Rating does not override a dead submit path or a paid-only gate.

## Legend

| Status | Meaning |
| --- | --- |
| `listed` | Live public listing. |
| `queued` | Submitted and waiting in a free review or launch queue. |
| `in review` | Submitted and under manual review. |
| `submitted` | Filed successfully, with no separate queue or review state. |
| `account-pending` | Site reviewed; an account must be created before a listing can be filed. |
| `pending-user` | Blocked on a decision, account preference, captcha, or a required form field. |
| `badge-required` | A free listing is available only if a badge or footer link is placed; waiting on approval to do that. |
| `paid-only` | No usable free path right now. Do not pay without approval. |
| `dead` | The site or submit path is gone (for example a parked domain). |
| `not started` | Relevant or still being assessed; no submission yet. |
| `candidate` | Newly found, not yet in the submission queue. |

A confirmation or thanks URL in the UM / ATL link columns is proof of a filing, not always a live public listing. Some queues hide the page until launch day.

## Pacing policy

Work slowly and deliberately. Complete at most one listing or submission every couple of hours. Before filing anything, re-read the live form, the site's current rules, and the product copy, and check that the description, tags, links, and required assets actually match the form. Prefer quality and accuracy over volume.

Do not pay for a listing, a skip-the-queue upgrade, or a featured placement without approval. Do not place or promise a badge or footer link until that is approved. If a site needs a personal account (Product Hunt, Hacker News, and similar), wait for a decision on whether an existing login should be used.

## Files

| Path | What it is |
| --- | --- |
| [TRACKER.md](TRACKER.md) | Full ranked markdown table of every directory. |
| [data/directories.csv](data/directories.csv) | Source of truth for statuses, links, and notes. |
| [submission-kit.md](submission-kit.md) | Product names, taglines, descriptions, tags, and asset checklist. |
| [CHANGELOG.md](CHANGELOG.md) | Dated record of publications and status changes. |
| [render_tracker.py](render_tracker.py) | Regenerates `TRACKER.md` and the status counts in this README from the CSV. |
| [PUBLIC-DIRECTORIES.md](PUBLIC-DIRECTORIES.md) | Public, reusable directory list (no private submission statuses). |
| [render_public_directories.py](render_public_directories.py) | Regenerates `PUBLIC-DIRECTORIES.md` from the CSV. |
