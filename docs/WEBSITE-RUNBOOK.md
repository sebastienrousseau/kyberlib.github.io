<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# kyberlib.com Website Runbook

Domain: kyberlib.com · Repository: sebastienrousseau/kyberlib.github.io · Worker: kyberlib
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md`, filled in for this site. Output
directory: `public`. Security contact: `mailto:sebastienrousseau@users.noreply.github.com`.
Policy: <https://sebastienrousseau.com/about/#security>. Retired paths:
`/documentation` (and everything under it) to
<https://docs.kyberlib.com/kyberlib/index.html>, a zone rule.

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `kyberlib` is now `kyberlib-site` and `kyberlib-preview` is now
  `kyberlib-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route kyberlib.com/*
  (`wrangler.jsonc`: `kyberlib-preview` on workers.dev, `env.production`
  `kyberlib` with route `kyberlib.com/*`, zone_name `kyberlib.com`;
  2026-12-08 `npx wrangler@4.168.0 deploy --dry-run` passes for both).
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (`wrangler.jsonc`; `worker/notFound.js` answers `/404` and `/404/`
  with status 404).
- [x] Deploy workflow: preview on pull requests, production from main
  (`.github/workflows/deploy-cloudflare.yml`: dry run on pull requests,
  preview on `feat/**` pushes, production on `main`).
- [x] Deploy token created by the owner and stored as a secret
  (2026-12-08 `gh secret list`: CLOUDFLARE_API_TOKEN and
  CLOUDFLARE_ACCOUNT_ID, set 2026-12-05; values never read).
- [ ] GitHub Pages kept as fallback until one release has shipped.
  The Pages workflow is removed in 0.0.18, so main deploys only the
  Worker; the last Pages deployment stays configured as the fallback
  until the live domain is verified on the Worker, then the Pages site
  is deleted (`gh api -X DELETE repos/sebastienrousseau/kyberlib.github.io/pages`).
  Pending.

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone script
  (2026-12-08 `dig +dnssec kyberlib.com @1.1.1.1`: no `ad` flag).
- [ ] Apex and www proxied; verification records DNS-only. Pending: owner
  zone script (apex and www resolve to Cloudflare addresses; the record
  types and proxy flags need the API).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08 `dig`:
  `v=spf1 -all`; `_dmarc` `p=reject; sp=reject`; MX `0 .`).
- [x] CAA (2026-12-08 `dig CAA kyberlib.com`: letsencrypt.org, pki.goog,
  ssl.com, digicert.com, comodoca.com, issue and issuewild).
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (`http://kyberlib.com/` answers 301 to
  https; the other settings need the API).
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner zone script (2026-12-08 the apex sends
  `max-age=31536000; includeSubDomains; preload`; preload list
  submission not checked).
- [x] Redirect 1: retired paths (/documentation), ordered first
  (2026-12-08 `https://kyberlib.com/documentation/` answers 301 to
  `https://docs.kyberlib.com/kyberlib/index.html`).
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08 `https://www.kyberlib.com/about/?q=1` answers 301 to
  `https://kyberlib.com/`, dropping path and query; `http://www` takes
  two hops).
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (2026-12-08 `/about/index.html` answers 200).
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers 307; the zone rule makes it one 301).
- [ ] Security headers rule, CSP covering every third-party host. Pending:
  owner zone script (2026-12-08 the apex sends nosniff, Referrer-Policy,
  Permissions-Policy and X-Frame-Options; the CSP with per-page script
  hashes comes from ssg's `_headers`, which Workers static assets apply).
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner
  zone script.
- [ ] Rate limit, log read after one week. Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script.
- [x] security.txt: Contact mailto:sebastienrousseau@users.noreply.github.com, Policy
  https://sebastienrousseau.com/about/#security, Expires 2027-10-30
  (`.well-known/security.txt`, copied to the output by post-build.py;
  root `security.txt` is the same file, from ssg).

## 3. Build
- [x] ssg at the latest release, pinned in mise (2026-12-08
  `gh release list -R sebastienrousseau/static-site-generator --limit 1`:
  v0.0.77; `mise.toml` pins `cargo:ssg` 0.0.77; CI checks the archive
  SHA-256 4e2633b0...5452, matched against the release asset).
- [x] Post-build script idempotent; drops unpublished outputs
  (`scripts/prune-output.py`: a second run leaves the tree hash
  unchanged; drops nested sitemap/feed copies, news-sitemap.xml, CNAME,
  ssg build caches, `/404/`, the self-hosted logo; ai-plugin.json and
  mcp.json are off in `ssg.toml`).
- [x] No development host in the output (`scripts/check-seo.py` in
  `make build`: 0 problems).

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/
  (`scripts/check-seo.py`: 0 problems, 2026-12-08).
- [x] Titles <= 60, descriptions 110 to 160, unique (2026-12-08 scan of
  17 built pages; terms and accessibility descriptions lengthened to
  122 and 119 characters).
- [x] One h1 per page (same scan).
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (404.html carries `noindex, follow`; sitemap lists 16 pages, no 404;
  the site has no thank-you page).
- [x] JSON-LD valid (`ssg audit` jsonld gate OK).
- [x] llms.txt (written by post-build.py from the sitemap entries).
- [x] Every external link 200; forms post to real endpoints (2026-12-08:
  39 external links, all 200; crates.io needs `Accept: text/html`; the
  contact form posts to formspree.io).
- [ ] Image alt, width and height; social cards. Every image has alt,
  width and height, and every page names its 1200x630 Open Graph card on
  cloudcdn.pro (`og-<slug>-0.0.25.png`); the build fails otherwise.
  The repository serves no image. Pending: the owner uploads the staged
  photographs, demo and cards to cloudcdn.pro/kyberlib/v1/images/; until
  then those URLs return 404.

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones removed.
  Pending: owner (two google-site-verification TXT records exist).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner
  (ahrefs-site-verification TXT record exists).
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release
- [ ] feat/v<next> pull request, preview checked, merged by the owner.
  PR #9 (feat/v0.0.18). Preview checked 2026-12-08 on
  kyberlib-preview.team-rousseau-account.workers.dev at be6bb03: `/` 200,
  `/no-such-page` 404 with the site's 404 page, `/404` and `/404/` 404,
  all 16 sitemap URLs 200, `/about` and `/about/index.html` 307 to
  `/about/`, `.ssg-plugin-cache.json`, `CNAME` and `/logo.svg` 404, no
  development host, logo from cloudcdn.pro, CSP from `_headers`.
  Merged 2026-12-08. Next: the feat/v0.0.25 pull request.

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending.

## Log
- 2026-12-08: migration to Workers static assets prepared on
  feat/v0.0.18; zone checks above read with curl and dig.
- 2026-12-12: feat/v0.0.25 for kyberlib 0.0.25: design ported from the
  remit theme of pain001.com, every image moved to cloudcdn.pro, content
  checked against the kyberlib repository at 0.0.25. Pending: the image
  upload, the enclave theme update in ssg-themes (THEME_SHA), merge.
