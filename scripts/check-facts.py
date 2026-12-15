#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail when the site's release facts lag the latest kyberlib release.

Checks, against the latest GitHub release of sebastienrousseau/kyberlib
and the workspace Cargo.toml at that tag:

- VERSION equals the release version;
- the first changelog entry is that version;
- every "kyberlib X.Y.Z needs Rust A.B" names that version and the MSRV;
- every "Rust A.B or newer" names the MSRV.

Usage: check-facts.py [--version V --msrv M]  (the flags skip the network)
"""
import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

REPO = "sebastienrousseau/kyberlib"
POSTS = Path("_posts")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "kyberlib-site-facts"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def latest_release():
    data = json.loads(fetch(f"https://api.github.com/repos/{REPO}/releases/latest"))
    tag = data["tag_name"]
    cargo = fetch(f"https://raw.githubusercontent.com/{REPO}/{tag}/Cargo.toml")
    msrv = re.search(r'^rust-version\s*=\s*"([0-9.]+)"', cargo, re.M)
    if not msrv:
        sys.exit(f"no rust-version in Cargo.toml at {tag}")
    return tag.lstrip("v"), msrv.group(1)


def problems(version, msrv):
    found = []
    site_version = Path("VERSION").read_text(encoding="utf-8").strip()
    if site_version != version:
        found.append(f"VERSION is {site_version}, latest release is {version}")
    first = re.search(r"^##\s+([0-9]+\.[0-9]+\.[0-9]+)", (POSTS / "changelog.md").read_text(encoding="utf-8"), re.M)
    if not first or first.group(1) != version:
        found.append(f"changelog starts at {first and first.group(1)}, latest release is {version}")
    for page in sorted(POSTS.glob("*.md")):
        if page.name == "changelog.md":
            continue
        text = page.read_text(encoding="utf-8")
        for v, m in re.findall(r"kyberlib ([0-9]+\.[0-9]+\.[0-9]+) needs Rust ([0-9.]+)", text):
            if (v, m) != (version, msrv):
                found.append(f"{page}: 'kyberlib {v} needs Rust {m}', expected {version} and {msrv}")
        for m in re.findall(r"Rust ([0-9]+\.[0-9]+) or newer", text):
            if m != msrv:
                found.append(f"{page}: 'Rust {m} or newer', MSRV is {msrv}")
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version")
    ap.add_argument("--msrv")
    args = ap.parse_args()
    version, msrv = (args.version, args.msrv) if args.version and args.msrv else latest_release()
    found = problems(version, msrv)
    for p in found:
        print(f"ERROR: {p}", file=sys.stderr)
    if found:
        return 1
    print(f"OK: site facts match kyberlib {version} (MSRV {msrv})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
