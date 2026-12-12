#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check, and on request render, every page's Open Graph card.

Every image the site shows is served from cloudcdn.pro, so each page's
front matter names its card there:
https://cloudcdn.pro/kyberlib/v1/images/og-<slug>-<VERSION>.png, 1200x630.

- Without arguments (the build): fails unless every built page's og:image
  and twitter:image are exactly that URL, with 1200x630 declared.
- With --render DIR: also renders each card (the page title and
  description on the site palette, with the logo) through headless Chrome
  into DIR/og-<slug>-<VERSION>.png, ready to upload to cloudcdn.pro. A
  published image is never replaced, so the VERSION in the name moves
  with each release. Set CHROME to choose the binary.
"""

from __future__ import annotations

import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

CONFIG = tomllib.loads(Path("ssg.toml").read_text(encoding="utf-8"))
BASE = CONFIG["base_url"].rstrip("/")
VERSION = Path("VERSION").read_text(encoding="utf-8").strip()
CDN = "https://cloudcdn.pro/kyberlib/v1/images/"
OUT = Path(CONFIG["output_dir"])
LOGO = Path("static/logo.svg").read_text(encoding="utf-8")
WIDTH, HEIGHT = 1200, 630
SKIP = {"404", "offline", "thanks"}
CHROME_CANDIDATES = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
)
TITLE = re.compile(r'<meta property="og:title" content="([^"]*)"')
DESCRIPTION = re.compile(r'<meta name="description" content="([^"]*)"')
OG_IMAGE = re.compile(r'(<meta property="og:image" content=")[^"]*(")')
OG_WIDTH = re.compile(r'(<meta property="og:image:width" content=")[^"]*(")')
OG_HEIGHT = re.compile(r'(<meta property="og:image:height" content=")[^"]*(")')
TWITTER_IMAGE = re.compile(r'(<meta name="twitter:image" content=")[^"]*(")')

CARD = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;background:#f5f4f1;color:#14161c;
font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}}
.card{{box-sizing:border-box;position:absolute;inset:40px;padding:56px 64px;display:flex;flex-direction:column;
background:#ffffff;border-radius:28px;box-shadow:0 24px 60px -16px rgb(17 19 24 / 16%)}}
.brand{{display:flex;align-items:center;gap:18px;font-size:34px;font-weight:600;letter-spacing:-0.03em}}
.brand svg{{width:64px;height:64px}}
.dot{{color:#004a99}}
h1{{font-size:60px;line-height:1.05;margin:44px 0 22px;font-weight:600;letter-spacing:-0.04em}}
p{{font-size:28px;line-height:1.4;margin:0;color:#3a3d45;max-width:1000px}}
.url{{margin-top:auto;font-size:24px;font-weight:500;color:#004a99}}
</style></head><body><div class="card">
<div class="brand">{logo}<span>kyberlib<span class="dot">.</span></span></div>
<h1>{title}</h1><p>{description}</p><div class="url">{host}</div>
</div></body></html>"""


def find_chrome() -> str:
    for candidate in (os.environ.get("CHROME"), *CHROME_CANDIDATES):
        if candidate and (shutil.which(candidate) or Path(candidate).is_file()):
            return candidate
    sys.exit("og_images: no Chrome or Chromium found; set CHROME")


def slug_for(page: Path) -> str:
    rel = page.parent.relative_to(OUT).as_posix()
    return "home" if rel == "." else rel.replace("/", "-")


def pages() -> list[Path]:
    found = sorted(OUT.rglob("index.html"))
    return [p for p in found if slug_for(p) not in SKIP]


def card_html(page_html: str) -> str:
    title = TITLE.search(page_html)
    description = DESCRIPTION.search(page_html)
    if not title or not description:
        raise ValueError("page has no og:title or description")
    host = BASE.split("://", 1)[-1]
    return CARD.format(
        w=WIDTH,
        h=HEIGHT,
        logo=LOGO,
        title=title.group(1),
        description=description.group(1),
        host=html.escape(host),
    )


def render(chrome: str, card: str, target: Path, workdir: Path) -> None:
    source = workdir / f"{target.stem}.html"
    source.write_text(card, encoding="utf-8")
    # Its own profile, so a running Chrome on the same machine is never shared.
    command = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-first-run",
        "--no-default-browser-check",
        f"--user-data-dir={workdir / 'profile'}",
        f"--window-size={WIDTH},{HEIGHT}",
        "--force-device-scale-factor=1",
        f"--screenshot={target.resolve()}",
        source.as_uri(),
    ]
    subprocess.run(command, check=True, capture_output=True, timeout=60)
    if not target.is_file() or target.stat().st_size == 0:
        raise RuntimeError(f"Chrome wrote no image for {target.name}")


def card_url(slug: str) -> str:
    return f"{CDN}og-{slug}-{VERSION}.png"


def check_meta(page_html: str, url: str) -> list[str]:
    problems = []
    for pattern, value in (
        (OG_IMAGE, url),
        (TWITTER_IMAGE, url),
        (OG_WIDTH, str(WIDTH)),
        (OG_HEIGHT, str(HEIGHT)),
    ):
        found = [m.group(0) for m in pattern.finditer(page_html)]
        want = pattern.pattern.split("(")[1].split(")")[0].replace("\\", "")
        if len(found) != 1 or f'"{value}"' not in found[0]:
            problems.append(f"{want}{value}")
    return problems


def main(argv: list[str]) -> int:
    cli = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    cli.add_argument("--render", metavar="DIR", type=Path)
    args = cli.parse_args(argv[1:])
    chrome = find_chrome() if args.render else None
    if args.render:
        args.render.mkdir(parents=True, exist_ok=True)
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        for page in pages():
            slug = slug_for(page)
            url = card_url(slug)
            page_html = page.read_text(encoding="utf-8")
            bad += [
                f"{page.relative_to(OUT)}: expected {p}"
                for p in check_meta(page_html, url)
            ]
            if chrome:
                render(
                    chrome,
                    card_html(page_html),
                    args.render / url.rsplit("/", 1)[1],
                    Path(tmp),
                )
    for line in bad:
        print(line, file=sys.stderr)
    if bad:
        return 1
    done = len(pages())
    where = f", rendered into {args.render}" if args.render else ""
    print(
        f"og_images: {done} pages point at their {WIDTH}x{HEIGHT} card on cloudcdn.pro{where}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
