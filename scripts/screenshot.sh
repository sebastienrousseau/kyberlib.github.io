#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Render the home page (1500x1000, light scheme) with headless Chrome into
# ${SHOT_DIR:-build}/kyberlib-com-<VERSION>.png, for upload to
# cloudcdn.pro/kyberlib/v1/images/. README.md shows it from there: every
# image is served from cloudcdn.pro, never from this repository. A
# published image is never replaced, so the name carries the version.
# Run `make build` first.
set -euo pipefail

chrome="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
command -v "$chrome" >/dev/null 2>&1 || [ -x "$chrome" ] || { echo "set CHROME to a Chrome or Chromium binary" >&2; exit 1; }
[ -f public/index.html ] || { echo "public/ is missing; run make build first" >&2; exit 1; }

out="${SHOT_DIR:-build}"
mkdir -p "$out"
target="$(cd "$out" && pwd)/kyberlib-com-$(cat VERSION).png"
port=8766
python3 -m http.server "$port" --bind 127.0.0.1 --directory public >/dev/null 2>&1 &
server=$!
profile="$(mktemp -d)"
trap 'kill "$server"; rm -rf "$profile"' EXIT
for _ in $(seq 1 50); do curl -fs "http://127.0.0.1:$port/" >/dev/null 2>&1 && break; sleep 0.1; done

# Light scheme pinned, so the image does not depend on the machine's appearance.
"$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1500,1000 \
  --user-data-dir="$profile" --blink-settings=preferredColorScheme=1 --force-device-scale-factor=1 \
  --screenshot="$target" "http://127.0.0.1:$port/" >/dev/null 2>&1
echo "wrote $target"
