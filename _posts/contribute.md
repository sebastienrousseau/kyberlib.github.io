---
name: "kyberlib"
short_name: "kyberlib"
title: "Contributing to kyberlib: rules for post-quantum Rust code"
description: "How to contribute to kyberlib: issues first, Conventional Commits, tests with every change, and the constant-time rules for its FIPS 203 ML-KEM Rust code."
keywords: "contribute to kyberlib, kyberlib pull request, kyberlib contributing guide"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Contributing"
headline: "Contributing to kyberlib"
lead: "A summary of the project's contributing guide; the guide in the repository is the reference."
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
form_origin: "https://formspree.io"
product_version: "0.0.25"
footer_independence: "kyberlib is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer."
photo_credits: "Photographs: quantum-computer renders by <a href=\"https://unsplash.com/photos/V70-ng4FuiA\">Galina Nelyubova</a> (Unsplash+ License); silicon wafer by <a href=\"https://unsplash.com/photos/qOx9KsvpqcM\">Laura Ockel</a>, glass chip by <a href=\"https://unsplash.com/photos/IQi4jAlVeOI\">A Chosen Soul</a> and desert dune by <a href=\"https://unsplash.com/photos/6KQETG8J-zI\">Daniel Olah</a> (Unsplash License); signal artwork by Sebastien Rousseau. <a href=\"/made-with-ssg/#image-credits\">Image credits</a>."
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-contribute-0.0.25.png"
breadcrumb_name: "Contributing"
---
## Before you write code

Open an [issue](https://github.com/sebastienrousseau/kyberlib/issues) first.
kyberlib is a cryptographic library, so changes face a higher bar and a longer
review than in most crates, and additions to the API are often declined.
Security bugs go through GitHub's
[private vulnerability reporting](https://github.com/sebastienrousseau/kyberlib/security/advisories/new), never
to a public issue.

## What every pull request needs

- A branch named for its type, such as `feat/...`, `fix/...` or `docs/...`.
- Conventional Commits: `<type>(<scope>): <subject>`, imperative, with the
  body wrapped at 72 characters.
- A test for every change in behaviour, in the same pull request.
- A green build on Rust 1.89 as well as stable.
- Clean `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo doc` and
  `cargo deny check`.
- For a breaking change, a CHANGELOG entry and an architecture decision
  record under `docs/adr/`.

## Rules for cryptographic code

These override the general Rust style guide where the two disagree:

1. No `/` or `%` on secret-derived integers; use Barrett or Montgomery
   reduction.
2. No branches that depend on secret data; use the constant-time `verify`
   and `cmov` helpers.
3. No allocation in the hot path: the crate must build as `no_std` with
   `alloc`.
4. Public types that hold secrets are not `Copy`, are `ZeroizeOnDrop`, and
   redact their `Debug` output.
5. No `unsafe`: the core crate is `#![forbid(unsafe_code)]` in every build,
   and SIMD will come from the libcrux backend, not hand-written intrinsics.

Changes to the cryptographic paths also need the NIST ACVP vectors, a Miri
pass and a fuzzing run; the commands are in the
[contributing guide](https://github.com/sebastienrousseau/kyberlib/blob/main/CONTRIBUTING.md).

## Licence of contributions

By submitting a contribution you agree that it is licensed under both MIT
and Apache-2.0, matching the project.

## Improving this website

The source of kyberlib.com is in the
[kyberlib.github.io repository](https://github.com/sebastienrousseau/kyberlib.github.io).
Report a mistake on the site there, or through the [contact page](/contact/).
