---
name: "kyberlib"
short_name: "kyberlib"
title: "How kyberlib.com is built, and credits for its photographs"
description: "How the kyberlib.com website is built with the Rust Static Site Generator and served by Cloudflare Workers, the checks each build runs, and the photo credits."
keywords: "static site generator, ssg rust, prism theme"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "How kyberlib.com is built"
lead: "The generator, the checks every build runs, where the images come from, and who took the photographs."
banks_menu: "true"
brand_name: "kyberlib"
brand_id: "kyberlib"
logo_url: "https://cloudcdn.pro/kyberlib/v1/logos/kyberlib.svg"
product_description: "Pure-Rust implementation of FIPS 203 ML-KEM (ML-KEM-512, ML-KEM-768 and ML-KEM-1024), the post-quantum key-encapsulation mechanism standardised from CRYSTALS-Kyber."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://www.apache.org/licenses/LICENSE-2.0\", \"https://opensource.org/licenses/MIT\"]"
repo_url: "https://github.com/sebastienrousseau/kyberlib"
package_url: "https://crates.io/crates/kyberlib"
api_docs_url: "https://docs.rs/kyberlib"
author_type: "Person"
author_name: "Sebastien Rousseau"
author_url: "https://sebastienrousseau.com/"
author_same_as: "[\"https://github.com/sebastienrousseau\", \"https://orcid.org/0009-0005-1434-284X\", \"https://www.linkedin.com/in/sebastienrousseau/\", \"https://medium.com/@BankingOnQuantum\", \"https://x.com/wwdseb\"]"
footer_feature_1_anchor: "fips-203-ml-kem"
footer_feature_1_label: "FIPS 203 ML-KEM"
footer_feature_2_anchor: "nist-acvp-conformance"
footer_feature_2_label: "ACVP conformance"
footer_feature_3_anchor: "kyberslash-clean-arithmetic"
footer_feature_3_label: "Timing side channels"
footer_feature_4_anchor: "no-std-and-embedded-targets"
footer_feature_4_label: "no_std targets"
footer_feature_5_anchor: "webassembly"
footer_feature_5_label: "WebAssembly"
footer_feature_6_anchor: "signed-releases"
footer_feature_6_label: "Signed releases"
api_docs_label: "API reference on docs.rs"
package_label: "kyberlib on crates.io"
repo_label: "Source on GitHub"
copyright_year: "2023–2026"
copyright_url: "https://sebastienrousseau.com/"
copyright_holder: "Sebastien Rousseau"
licence_note: "kyberlib is free software under the Apache License 2.0 or the MIT licence, at your option."
footer_tagline: "Made with ❤️ in London."
nav_feature_1_anchor: "fips-203-ml-kem"
nav_feature_1_title: "FIPS 203 ML-KEM"
nav_feature_1_desc: "ML-KEM-512, -768 and -1024 behind one trait."
nav_feature_2_anchor: "nist-acvp-conformance"
nav_feature_2_title: "NIST ACVP conformance"
nav_feature_2_desc: "180 of 180 NIST test vectors pass."
nav_feature_3_anchor: "kyberslash-clean-arithmetic"
nav_feature_3_title: "Timing side channels"
nav_feature_3_desc: "No division on secret values, checked in CI."
nav_feature_4_anchor: "webassembly"
nav_feature_4_title: "WebAssembly"
nav_feature_4_desc: "kyberlib-wasm for browsers and JavaScript runtimes."
nav_start_desc: "Add the crate and run a first key exchange."
nav_guide_desc: "Types, parameter sets and Cargo features."
nav_migration_desc: "From kyberlib 0.0.6 and other ML-KEM crates."
nav_performance_desc: "Measured timings and the constant-time check."
nav_security_1_anchor: "how-do-i-report-a-vulnerability"
nav_security_1_title: "Report a vulnerability"
nav_security_1_desc: "Privately, through GitHub's Security tab."
nav_security_2_anchor: "what-does-kyberlib-defend-against"
nav_security_2_title: "Threat model"
nav_security_2_desc: "What the library defends against, and what it leaves to you."
nav_security_3_anchor: "which-functions-are-constant-time"
nav_security_3_title: "Constant-time claims"
nav_security_3_desc: "Each claim labelled as measured or reviewed."
nav_security_4_anchor: "verifying-a-release"
nav_security_4_title: "Verify a release"
nav_security_4_desc: "SLSA provenance, cosign bundles and checksums."
nav_benchmarks_1_anchor: "how-fast-is-ml-kem-768"
nav_benchmarks_1_title: "ML-KEM-768 timings"
nav_benchmarks_1_desc: "Criterion means per operation for 0.0.25."
nav_benchmarks_2_anchor: "what-machine-was-that"
nav_benchmarks_2_title: "Test machine"
nav_benchmarks_2_desc: "CPU, core pinning, toolchain and backend."
nav_benchmarks_3_anchor: "is-decapsulation-constant-time"
nav_benchmarks_3_title: "Constant-time check"
nav_benchmarks_3_desc: "dudect timing tests and the release gate."
nav_benchmarks_4_anchor: "how-do-i-reproduce-them"
nav_benchmarks_4_title: "Reproduce the numbers"
nav_benchmarks_4_desc: "The commands to run from a clone."
nav_faq_1_anchor: "which-parameter-set-should-i-use"
nav_faq_1_title: "Which parameter set?"
nav_faq_1_desc: "ML-KEM-768 for most uses, and when to pick 512 or 1024."
nav_faq_2_anchor: "is-kyberlib-fips-140-3-validated"
nav_faq_2_title: "FIPS 140-3 status"
nav_faq_2_desc: "What ACVP conformance does and does not mean."
nav_faq_3_anchor: "does-it-support-hybrid-key-exchange-for-tls"
nav_faq_3_title: "Hybrid TLS"
nav_faq_3_desc: "X25519MLKEM768 and the other RFC 10024 groups."
nav_faq_4_anchor: "what-does-it-cost-and-under-which-licence"
nav_faq_4_title: "Cost and licence"
nav_faq_4_desc: "Free, under Apache-2.0 or MIT."
form_origin: "https://formspree.io"
product_version: "0.0.25"
footer_independence: "kyberlib is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer."
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-made-with-ssg-0.0.25.png"
breadcrumb_name: "Colophon"
---
## How is this site built?

kyberlib.com is generated by
[Static Site Generator](https://static-site-generator.com/) (ssg), an
open-source generator written in Rust, with the Enclave theme from the
[ssg-themes](https://github.com/sebastienrousseau/ssg-themes.github.io)
collection, derived from Prism, in the palette of the kyberlib logo. Each
change to the site's repository is built by GitHub Actions and served by
Cloudflare Workers static assets; nothing built is committed.

## What does the build check?

Every build checks the colour contrast of the theme, then runs the
generator's quality gate and audit: structured data, links, metadata,
accessibility, the content security policy and Subresource Integrity hashes.
A last check fails on non-canonical links, sitemap entries and Open Graph
URLs. A failure stops the deployment.

## Where do the images come from?

Every image is served from cloudcdn.pro, the project's image host: the
logo, the Open Graph cards, the demo recording and the photographs. The
demo is rendered from a recipe in the kyberlib repository; it shows real
commands and their real output.

## Image credits

The photographs come from [Unsplash](https://unsplash.com/). The two
quantum-computer renders by Galina Nelyubova are Unsplash+ images, used under
the [Unsplash+ License](https://unsplash.com/plus/license); the others are
used under the [Unsplash License](https://unsplash.com/license). The
photograph of the Commercialising Quantum Global stage is the maintainer's
own. Images are served from cloudcdn.pro.

| Photograph | Author | Used on |
| :--- | :--- | :--- |
| [Quantum computer processor with metallic wiring](https://unsplash.com/photos/V70-ng4FuiA) | Galina Nelyubova for Unsplash+ | Home page |
| [Quantum computer processor with copper rings](https://unsplash.com/photos/7ej8VWfwFsg) | Galina Nelyubova for Unsplash+ | Getting started |
| [Electronic circuit board illuminated by orange glowing rings](https://unsplash.com/photos/PovknxczbIg) | Brecht Corbeel | Why kyberlib |
| [A circuit board with a glowing ring and metallic spheres](https://unsplash.com/photos/D2bLauGNflE) | Brecht Corbeel | Benchmarks, home page |
| [Silicon wafer](https://unsplash.com/photos/qOx9KsvpqcM) | Laura Ockel | Features, Why kyberlib |
| [Glass processor render](https://unsplash.com/photos/IQi4jAlVeOI) | A Chosen Soul | Security, home page |
| [A computer generated image of a complex structure](https://unsplash.com/photos/tGGuWW28-5M) | A Chosen Soul | Why kyberlib |
| [Aerial photography of London skyline](https://unsplash.com/photos/Oja2ty_9ZLM) | Benjamin Davies | Why kyberlib, home page |
| [Desert dune at night](https://unsplash.com/photos/6KQETG8J-zI) | Daniel Olah | Home page |
| [Grey concrete building](https://unsplash.com/photos/2_K82gx9Uk8) | Etienne Martin | For banks |
| [Purple and blue light digital wallpaper](https://unsplash.com/photos/8bghKxNU1j0) | JJ Ying | FAQ |
| Commercialising Quantum Global 2026 stage, London | Sebastien Rousseau | Why kyberlib |
