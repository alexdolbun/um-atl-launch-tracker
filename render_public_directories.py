#!/usr/bin/env python3
"""Generate PUBLIC-DIRECTORIES.md from data/directories.csv.

The public list is meant for anyone listing a startup. It leaves out
submission statuses, confirmation links, emails, vault identifiers, and
other internal tracker notes.

Run from the repository root:

    python3 render_public_directories.py

Or:

    python3 render_public_directories.py --root /path/to/um-atl-launch-tracker
    python3 render_public_directories.py --output /path/to/startup-directories.md
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

INTERNAL_PHRASES = [
    "submitted 20",
    "submitted um",
    "submitted atl",
    "reviewed 20",
    "waiting on",
    "nothing was submitted",
    "nothing was paid",
    "no account was created",
    "account created",
    "status set to",
    "status stays",
    "status corrected",
    "connected gmail",
    "connected email",
    "founder email",
    "http 500",
    "turnstile passed",
    "hidden text aimed at ai agents",
    "public agent/crawler",
    "do not promise or place a badge",
    "not submitted",
    "arctictradelanes was not",
    "unicornsmap form",
    "unicornsmap went",
    "unicornsmap was",
    "values used",
    "on hold",
    "pending a decision",
    "pending review",
    "bot fetch",
    "existing personal",
    "draft saved",
    "widget t",
    "for the founder",
    "owner approval",
    "ask the owner",
    "ask the user",
    "retry in a",
    "form filled",
    "not attempted",
    "has been received",
    "we'll review it",
    "we will review it",
    "pre-check search",
    "application submitted",
    "submission id",
    "we received your submission",
    "hidden agent instructions",
    "once approved it will appear",
    "account was created",
    "login is saved",
    "fields used:",
    "auto-filled launch date",
    "left empty or untouched",
    "the coin has been added",
    "awaiting validation",
    "no public listing url",
    "no hidden ai-agent text was seen",
    "no payment or badge was required",
    "after submit the site offered",
    "a duplicate search",
    "names used:",
    "um tags:",
    "atl tags:",
    "kit tagline",
    "required screenshot upload",
    "emailed private edit link",
    "the link itself is not recorded",
    "after each submit",
    "your submission is in",
    "listings are public after review",
    "all were declined",
    "primary category data",
    "a free account was created",
    "submit form fields:",
    "no fees, paid upsells",
    "both products were filed under",
    "short descriptions were lengthened",
    "no alternatives field on the form",
    "account email verification was still pending",
    "no verification email had arrived",
    "entered:",
    "names dropped",
    "no collaborations line",
    "will email the feature date",
    "the free queue is very long",
    "optional paid skip the line",
    "no logo, tags, long description",
    "newsletter preference",
    "hidden ai-agent instructions",
    "pro $49/month ($588/year) was declined",
    "faq and terms were not fully checked",
    "nothing was created",
    "existing-listing search was inconclusive",
    "cloudflare returned 429",
    "all declined",
    "unicornsmap and https://unicornsmap.com were entered",
    "website-save request returned a server error",
    "pricing page: free eur",
    "without owner consent",
    "do not use google oauth",
    "do not use oauth without",
    "both filed under",
    "cookie/ad-consent dialog left unanswered",
    "catalog had no prior listing",
    "name kept as",
    "could not be added",
    "turnstile check passed",
    "confirmation: \"thank you",
    "first screen of the homepage listing",
    "form was filled",
    "failed to submit application",
    "backend connection closed",
    "nothing was sent",
    "needs owner consent",
    "no captcha or hidden ai-agent text",
    "submission pending",
    "left as blocked-site",
    "type: commercial company",
    "role: founder",
    "one-line summary:",
    "non-commercial consent box was checked",
    "reach out to the contact email",
    "we'll review your listing",
    "contacting devpost support",
    "owner's approval",
    "submitted both products around",
    "tools-page search returned no results",
    "both were filed under",
    "both used the kit short description",
    "confirmation: \"tool submitted",
    "oauth needs the user's consent",
    "duplicate check:",
    "confirmation for both",
    "we'll check this domain",
    "if the site is live, it will be listed automatically",
    "do not invent pricing type",
    "only submit um if",
    "only submit if a live",
    "awaiting owner decision",
    "site search empty",
    "confirmation: 'added web site confirmation",
    "neither site was indexed before",
    "a url and an email only",
    "neither product listed yet",
    "next step is creating",
    "form review started",
    "planned categories",
    "contained hidden ai-agent text",
    "url slug (plan",
    "sign-up at /register",
    "no captcha seen.",
    "refusal message for some email providers",
    "password rules:",
    "public company sitemap",
    "no badge or backlink is required",
    "onboarding fields are only visible",
    "rel=ugc nofollow",
    "terms forbid accounts",
    "profile setup is a 6-step onboarding",
    "step 1 offers autofill",
    "autofill skipped",
    "read the manual steps",
    "plan: unicornsmap profile first",
    "no badge, payment or captcha",
    "manual onboarding reviewed",
    "step 2 of 6 asks",
    "steps 3-6 only appear",
    "marketing checkbox seen",
    "reviewed live.",
    "sign-in modal",
    "free launch: next queue slot",
    "7-day login streak",
    "subscribed to the weekly newsletter",
    "pro $49.99/yr",
    "neither project listed",
    "no hidden ai text",
    "plan: email account, um first",
    "submit form at /submit has a single url field",
    "free launch is queued (next free day",
    "commenting on other products can move",
    "no badge required; link is nofollow",
    "eligibility: independent-maker software",
    "paid tiers skipped",
    "mcp submit server",
    "review the ai-drafted listing",
    "submitted on the free launch",
    "launch slot shown:",
    "launch page pre-selected skip the line",
    "nothing paid.",
    "ai draft had unsupported claims",
    "categories: ai agents, investing",
    "no collaborations field",
    "no badge, comments or upvotes",
    "hidden ai-agent text on the site",
    "atl submitted via the free request-tool form",
    "your details reached the review inbox",
    "listings are checked before publication",
    "categories gis mapping, web maps",
    "no badge, payment or newsletter",
    "outbound links on listing pages have rel noopener",
    "um not yet submitted (later slot)",
    "um submitted via the same free form",
    "same confirmation.",
    "both products now in review",
    "form fields: project name*",
    "google sign-in only optional",
    "um entered with the kit name",
    "optional readme badge only for claimed",
    "um entered with mcp endpoint",
    "um entered with category research",
    "newsletter box left unchecked",
    "um endpoint returns 402",
    "resubmit after the site serves a standard x402",
    "needs owner ok before any email",
    "optional domain-ownership proof file not added",
    "um description is the kit long text",
]


























EMAIL_RE = re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.I)
VAULT_RE = re.compile(r"vault[ _-]?\d+", re.I)


def md_escape(value: str) -> str:
    text = (value or "").replace("\r\n", "\n").replace("\r", "\n")
    text = " ".join(text.split())
    return text.replace("|", "\\|")


def public_notes(raw: str) -> str:
    text = EMAIL_RE.sub("[email removed]", raw or "")
    text = VAULT_RE.sub("[id removed]", text)
    text = " ".join(text.split())
    parts = re.split(r"(?<=[.!?])\s+", text)
    kept = []
    for part in parts:
        if not part.strip():
            continue
        low = part.lower()
        if any(p in low for p in INTERNAL_PHRASES):
            continue
        stripped = part.strip()
        if stripped in {"...", "…"}:
            continue
        kept.append(stripped)
    text = " ".join(kept).strip()
    text = re.sub(r"(?:^|(?<=[.!?]\s))Thank you\.(?:\s|$)", " ", text, flags=re.I)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"^(?:And |Also |Then )", "", text).strip()
    if len(text) > 420:
        cut = text[:417].rsplit(" ", 1)[0]
        text = cut + "…"
    return text


def intro(count: int) -> str:
    return f"""# Startup and product directories

This is a reusable list of launch, review, GIS, OSINT, Web3 and related directories where a startup or product can be listed. It is free for anyone to use when listing their own company.

Maintained by [@alexdolbun](https://x.com/alexdolbun); open to collaborations and listings on [UnicornsMap.com](https://unicornsmap.com) and [ArcticTradeLanes.com](https://arctictradelanes.com).

The full submission tracker is at [github.com/alexdolbun/um-atl-launch-tracker](https://github.com/alexdolbun/um-atl-launch-tracker).

This file is generated from that tracker's `data/directories.csv`. Costs, account rules and link attributes change, so check the official site before you submit. The list does not authorize payment or badge placement.

**{count} directories** are in the table below.
"""


def render(rows: list[dict]) -> str:
    lines = [
        intro(len(rows)),
        "| Name | URL | Category | Cost | Dofollow | Account | Notes |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        name = md_escape(row.get("name", ""))
        url = (row.get("url") or "").strip()
        name_cell = f"[{name}]({url})" if url else name
        lines.append(
            "| "
            + " | ".join(
                [
                    name_cell,
                    md_escape(url),
                    md_escape(row.get("category", "")),
                    md_escape(row.get("cost", "")),
                    md_escape(row.get("dofollow", "")),
                    md_escape(row.get("account_needed", "")),
                    md_escape(public_notes(row.get("notes", ""))),
                ]
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def find_root(explicit: Path | None) -> Path:
    if explicit:
        return explicit
    here = Path(__file__).resolve().parent
    for cand in (here, Path.cwd(), Path("/workspace/directory-tracker"), Path("/workspace/um-atl-launch-tracker")):
        if (cand / "data" / "directories.csv").is_file():
            return cand
    raise SystemExit("Could not find data/directories.csv")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    root = find_root(args.root)
    csv_path = root / "data" / "directories.csv"
    with csv_path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    text = render(rows)
    out = args.output or (root / "PUBLIC-DIRECTORIES.md")
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {out} ({len(rows)} directories)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
