<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to kyberlib.com are documented here.

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `kyberlib` is now `kyberlib-site` and
  `kyberlib-preview` is now `kyberlib-site-preview`. The route and the site are
  unchanged.

## [0.0.27] - 2026-12-17

In lockstep with kyberlib 0.0.27.

### Changed

- Release facts follow kyberlib 0.0.27: `VERSION`, every page's
  `product_version` and Open Graph card name, the install snippets, the
  changelog and about pages, the security page's supported version and
  verification recipe, and the banks page's verification steps, rerun
  against `v0.0.27` on 2026-12-17 (download and checksums, SLSA
  provenance, cosign: each passes).
- The benchmarks page keeps the 0.0.26 timings, since 0.0.27 changed no
  library code, and reports the 0.0.27 regression check (all seventeen
  benchmarks within the 5% gate) and the 0.0.27 dudect run (largest
  |t| 2.11); the security and banks pages cite that run.
- The README screenshot is `kyberlib-com-0.0.27.png` on cloudcdn.pro.

## [0.0.26] - 2026-12-17

In lockstep with kyberlib 0.0.26.

### Changed

- Release facts follow kyberlib 0.0.26: `VERSION`, every page's
  `product_version` and Open Graph card name, the install snippets, the
  changelog page, the about page and the release verification steps,
  rerun against `v0.0.26` on 2026-12-17.
- The benchmarks page shows the 0.0.26 timings with the `kyberlib-simd`
  kernels and the typed keys' cache, the regression check against
  0.0.25, the white paper's comparison with `ml-kem` 0.3.8 and the three
  0.0.26 dudect tests.
- The crate comparison is refreshed from the crates.io API on
  2026-12-17, and no longer lists SIMD as a gap.

### Fixed

- The features, home, contribute, FAQ and why pages said kyberlib has
  no `unsafe` code and no SIMD path, and that SIMD would come from the
  libcrux backend. From 0.0.26 the SIMD kernels and all of the
  project's `unsafe` code live in `kyberlib-simd`, behind the default
  `simd` feature; the core still forbids `unsafe`.

## [0.0.25] - Unreleased

In lockstep with kyberlib 0.0.25; the site's version now follows the
library's, and the build fails unless `VERSION`, every page's
`product_version` and the changelog page agree.

### Changed

- The design follows pain001.com: its remit layout, header, footer,
  tiles, proof grid, dark install band and type scale, recoloured from the kyberlib logo (accent
  `#004a99` light, `#8fc5ff` dark) and checked by `scripts/contrast.py`.
  No web fonts. The theme and reduce-motion switches are in the footer,
  and motion follows `prefers-reduced-motion`.
- The home page opens on a dark product stage: the headline, lead and
  install command centred, then a quantum computer render that fades
  into the stage. Sections are spaced 64 to 144 px apart, card photos
  run edge to edge, the long-form block is one centred column, and the
  code sample scrolls sideways on a phone instead of wrapping.
- Inner pages use one centred column at the reading measure (68ch):
  the header, the photo and the article share its edges, so the text
  fills the column instead of stopping short of a wider header.
- Every image is served from cloudcdn.pro: the logo, the photographs
  (two Unsplash+ renders by Galina Nelyubova, Unsplash License photos by
  Laura Ockel, A Chosen Soul and Daniel Olah, and the maintainer's own
  signal artwork; AVIF and WebP, `srcset`, width and height, lazy below the
  fold), the 0.0.25 demo recording and one Open Graph card per page,
  `og-<slug>-0.0.25.png`. `scripts/og_images.py` now checks that every
  page names its card there, and renders the cards only on request
  (`make og-cards`). `static/images/screenshot.png` is removed;
  `make screenshot` writes a versioned file for upload.
- Content checked against the kyberlib repository at 0.0.25: the
  hybrid groups cite RFC 10024; the benchmarks page shows the 0.0.25
  figures, host, regression check against 0.0.24 and dudect results
  (gate 4.5); the security page's constant-time table uses the labels
  of kyberlib's SECURITY.md; the audit is tracked in issue #280; SBOMs
  are listed for the published crates only; the FAQ describes
  kyberlib-cli as an experimental preview; the home page carries the
  kyberlib ecosystem table.
- New "For banks" page (`/for-banks/`), linked from the header, the
  footer and the home page: a release-verification panel whose four
  commands were run against v0.0.24, the six evidence artefacts, a risk
  review table (FIPS 140-3, audit, timing, data handling, supply chain,
  continuity, vulnerabilities), why now (NCSC and EU PQC timelines),
  the maintenance policy and what kyberlib is not.
- "For banks" in the header opens a panel like Features and Docs: the
  page, its evidence, risk review, why now and maintenance policy, and
  the FAQ's answer on when a different library fits better.
- New "Why kyberlib?" page (`/why/`), first in the For banks menu and
  in the footer: the quantum risk, why act now, what kyberlib does, what
  it costs, how safe it is today, who is behind it, and further reading.
- The home page is rebuilt to sell the library before it proves it: a
  one-line promise ("Quantum-safe key exchange. In ten lines of Rust."),
  "Get the highlights" (180/180 vectors, 117 µs per key exchange, no
  unsafe code, three security levels, free), "Three calls. One shared
  secret." explaining ML-KEM in three steps, the code, the demo, a
  "why now" band with the UK deadlines, then the parameter sets (with
  ML-KEM-768 marked recommended), the six tested promises, the evidence
  and the research.
- Every photograph is credited: three images with no traceable source
  are replaced by Unsplash License photographs (Brecht Corbeel, A Chosen
  Soul, Benjamin Davies), Benchmarks gets a processor photograph, and
  the credits live only in the colophon's Image credits table, not in
  every footer.
- SEO and AI discovery: robots.txt names the search and AI crawlers it
  welcomes and carries a Content-Signal line; production deploys ping
  IndexNow (Bing, Yandex, Seznam, Naver) with every sitemap URL.
- The Why page has its own layout: a dark hero with a quantum-computer
  photograph, a four-figure stat band, photo-and-text rows for the risk,
  the deadlines and what kyberlib does, safety cards, a "who is behind
  it" band with the EPAA papers, and nine article cards.
- The maintainer's post-quantum work is linked where reviewers look: his
  membership of the EPAA Quantum-Safe Working Group and its two papers
  (on the Why, For banks and About pages and a new "Research behind the
  code" section on the home page), and his articles on
  sebastienrousseau.com and in Banking On Quantum.
- The copyright line runs from 2023, when kyberlib started on GitHub:
  "© 2023–2026".
- Structured data: SoftwareSourceCode at version 0.0.25 and a
  BreadcrumbList on every inner page.

### Fixed

- The Version Check was red: kyberlib 0.0.24 was missing from the
  changelog page. 0.0.24 and 0.0.25 are described now.
- The changelog page said the 0.0.19 timing advisory was published; it
  is not yet, so the claim is removed.

### Added

- Image credits: in the footer of every page and on the colophon page.

## [0.0.18] - Unreleased

In lockstep with kyberlib 0.0.23.

### Fixed

- The weekly Version Check was red: kyberlib 0.0.22 and 0.0.23 were
  missing from the changelog page. Both are described now, and the
  install snippets, the about page and the release verification
  commands name 0.0.23, with the provenance bundle
  (`.crate.intoto.jsonl`) and the renamed cosign bundle
  (`.crate.sigstore.json`) that 0.0.23 attaches. The home page's
  "In numbers" block still says it was counted at 0.0.21: it comes
  from the theme.
- The terms and accessibility descriptions were under the 110
  characters WEBSITE-STANDARD asks for.

### Added

- `docs/WEBSITE-RUNBOOK.md`: the standard's runbook, ticked with
  evidence.

- Cloudflare Workers static assets host the site (WEBSITE-STANDARD
  section 1): `wrangler.jsonc` deploys `kyberlib-preview` on workers.dev
  from `feat/**` pushes and `kyberlib` on the `kyberlib.com/*` route from
  `main`, through `.github/workflows/deploy-cloudflare.yml` (a dry run
  on pull requests). A missing page gets the site's 404 page with a 404
  status, and `worker/notFound.js` answers `/404` with a 404 too.
- `mise.toml` pins ssg 0.0.77, the version CI installs by SHA-256.
- Dependabot keeps the SHA-pinned GitHub Actions current.

### Removed

- `.github/workflows/pages.yml`: `main` deploys the Worker only. The
  last GitHub Pages deployment stays as the fallback until kyberlib.com
  is verified on the Worker, then the Pages site is deleted.

### Changed

- The layouts come from the renamed, brand-free `enclave` theme
  (formerly `kyberlib`) in ssg-themes.github.io. The product copy the
  old layouts printed now lives in each page's front matter, so the
  pages render as before.
- The build writes `public/` instead of `docs/`, so `docs/` holds the
  repository's own documents.
- `scripts/prune-output.py` drops what the host must not serve: ssg's
  per-page copies of sitemap.xml, rss.xml, robots.txt and manifest.json,
  the news sitemap, CNAME, ssg's build caches, and `/404/` (the 404
  page is the root 404.html, now marked noindex and left out of the
  feeds).
- The logo and favicon come from cloudcdn.pro.
- No `/.well-known/ai-plugin.json` or `mcp.json`: they named an OpenAPI
  file, an MCP endpoint and a mailbox the site does not have.
- The API guide moves from /documentation/ to /guide/. kyberlib.com
  redirects /documentation to the API reference on docs.kyberlib.com,
  so the page there could not be reached, and the sitemap, the header
  panel, the footer and in-page links all pointed at a redirect. The
  layouts come from ssg-themes 4edd477, which carries the same move.

## [0.0.17] - Unreleased

In lockstep with kyberlib 0.0.21.

### Changed

- Pages describe kyberlib 0.0.21, the latest release: install snippets,
  the about page, release verification commands, and changelog entries
  for 0.0.20 and 0.0.21. The changelog lead says 0.0.12 to 0.0.16 have
  GitHub releases though they never reached crates.io. The home page's
  "In numbers" block is recounted at 0.0.21 from theme commit
  `17008a0`; its four figures are unchanged.

## [0.0.16] - Unreleased

In lockstep with kyberlib 0.0.16.

### Added

- `scripts/check-seo.py` runs in `make build` and fails on the URL
  defects Ahrefs Site Audit reports: internal links to `index.html` or
  `.html`, sitemap entries that are not a page's canonical URL, hreflang
  and `og:url` values that differ from the canonical, and published URLs
  on a development host.
- `make theme-sync`, and a CI job that fails when `_layouts/` differs
  from `themes/kyberlib` in ssg-themes.github.io at the pinned commit.

### Changed

- Pages describe kyberlib 0.0.19, the latest release: install snippets,
  the about page, release verification commands and a 0.0.19 changelog
  entry. The home page's "In numbers" block is recounted at 0.0.19
  (Rust 1.89, not 1.74; `kyberlib-asm`, removed in 0.0.16, is gone),
  from theme commit `2afad61`.
- The scheduled version check pins `actions/checkout` by commit.
- The layouts now come from the `kyberlib` site theme in
  ssg-themes.github.io. With them the site takes the gallery's 44px
  round mode control, masthead links at least 44px wide (WCAG 2.5.5),
  a Display P3 block for the accent and focus colours, and the theme's
  code comment colour, which follows the mode toggle.
- Built with ssg 0.0.77 (was 0.0.73), the latest release, locally and
  in both workflows; CI checks the SHA-256 published with the release.
- The pages describe kyberlib 0.0.18, the latest release (27 November
  2026): install snippets without the removed `kyber768` feature, the
  `fips` backend, `Uake` and `Ake` under `hazmat::kex`, Rust 1.89, the
  hybrid and PKCS#8 crates, no AVX2 backend, and links to `docs/`. The
  changelog page gains 0.0.17 and 0.0.18, and the migration page a
  section for upgrades from 0.0.7 to 0.0.11.
- Titles of at most 60 characters and descriptions of 70 to 160 on
  every page (Ahrefs WI-15).

### Fixed

- Security reports went to the kyberlib.com contact address, which
  cannot receive mail (kyberlib.com has no MX record). `security.txt`, `SECURITY.md`
  and every page now point to GitHub's private vulnerability reporting,
  as the library's own policy does since 0.0.17.
- The home page said unsafe code was allowed by the AVX2 backend and
  that kyberlib needs Rust 1.74; neither is true since 0.0.16 and 0.0.11.

## [0.0.15] - Unreleased

First tagged release of the site. It ships at the kyberlib family's
version (`~/Code/AGENTS.md` §3), so the untagged 0.0.2 work is released
under this heading.

### Changed

- Built with ssg 0.0.73 (was 0.0.69), the latest release, locally and in
  both workflows; CI checks the published SHA-256 of the release archive.
- Pages describe kyberlib 0.0.11, the latest published release: version,
  install snippets, changelog entry (GHSA-3g97-82p7-9p2w), minimum Rust
  1.89 (was stated as 1.74), and the provenance and cosign examples.
- Rebuilt the site with Static Site Generator 0.0.69 and the Prism theme,
  coloured from the kyberlib logo, replacing the 2023 Shokunin site.
- Rewrote every page from the kyberlib repository at version 0.0.10: the
  site now describes FIPS 203 ML-KEM rather than CRYSTALS-Kyber Round 3,
  and drops text copied from another project.
- `make build` checks colour contrast (WCAG AAA), requires ssg's quality
  gate at 10/10, verifies every `#fragment` and SRI hash, renders one social
  image per page and runs `ssg audit`; the Pages workflow builds and deploys
  the result instead of uploading committed output.

## [0.0.1] - 2026-10-26 (merged, not tagged)

### Changed

- Licensed the site's source under Apache-2.0 OR MIT.
- Deployed GitHub Pages with GitHub Actions instead of from a branch.
