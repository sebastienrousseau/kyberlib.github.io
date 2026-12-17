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
nav_benchmarks_1_desc: "Criterion means per operation for 0.0.26."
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
product_version: "0.0.26"
footer_independence: "kyberlib is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer."
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-contribute-0.0.26.png"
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
5. No `unsafe` in the core: `kyberlib` is `#![forbid(unsafe_code)]` in every
   build. SIMD kernels go in `kyberlib-simd`, behind a safe API, each tested
   against the pure-Rust code (ADR 0011).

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
