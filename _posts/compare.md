---
name: "kyberlib"
short_name: "kyberlib"
title: "Rust ML-KEM crates compared: kyberlib, ml-kem, libcrux"
description: "Which FIPS 203 ML-KEM crate to use in Rust: kyberlib, ml-kem, libcrux-ml-kem, aws-lc-rs, oqs and pqcrypto, with the case where each one wins."
keywords: "Rust ML-KEM crate, ml-kem vs kyberlib, libcrux-ml-kem, aws-lc-rs ML-KEM, FIPS 203 Rust library, pqcrypto-kyber alternative"
author: "Sebastien Rousseau"
date: "2026-12-15"
news_publication_date: "2026-12-15"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Compare"
headline: "Which Rust ML-KEM crate should you use?"
lead: "Seven crates implement or wrap FIPS 203 ML-KEM. Most teams should not pick kyberlib; here is when each one is the right choice."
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
product_version: "0.0.27"
footer_independence: "kyberlib is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer."
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-compare-0.0.27.png"
breadcrumb_name: "Compare"
---
## Which crate should I pick?

Start from what your review will ask for, not from a feature list.

| If you need | Use | Why |
| :--- | :--- | :--- |
| A FIPS 140-3 validated module | `aws-lc-rs`, or kyberlib's `fips` feature | AWS-LC holds the certificate; kyberlib's `fips` feature runs its typed API inside that module and never falls back to its own code |
| Formal verification | `libcrux-ml-kem` | Verified with F\* and hax; eprint 2026/192 reported bugs in its verified surface, so treat proofs as a strong signal, not a guarantee |
| The most widely used pure-Rust crate | `ml-kem` | The RustCrypto default, with the most downstream crates (HPKE, TLS providers, hybrids) already built on it |
| A third-party audit | No pure-Rust crate has one | The nearest is `aws-lc-rs`'s FIPS 140-3 validation of the C module. kyberlib's audit is [not done yet](/security/#has-it-been-audited) |
| Evidence to hand a reviewer | kyberlib | Each claim links to a check in CI or a record kept per release (see below) |
| Kyber Round 3 compatibility | `pqcrypto-kyber`, then migrate | Unmaintained, and Round 3 is not FIPS 203; the [migration guide](/migration/) covers the move |

## How do the crates differ?

Versions, minimum Rust versions, licences and downloads are from the
crates.io API on 17 December 2026.

| Crate | Version | MSRV | Licence | Approach | Downloads, 90 days |
| :--- | :--- | :--- | :--- | :--- | ---: |
| kyberlib | 0.0.27 | 1.89 | MIT or Apache-2.0 | Pure Rust; `unsafe` only in the opt-out `kyberlib-simd` kernels; optional AWS-LC backend | 951 |
| `ml-kem` | 0.3.8 | 1.89 | Apache-2.0 or MIT | Pure Rust (RustCrypto) | 16.4 million |
| `libcrux-ml-kem` | 0.0.13 | 1.88 | Apache-2.0 | Pure Rust, formally verified (Cryspen) | 3.0 million |
| `aws-lc-rs` | 1.20.0 | 1.71 | ISC and (Apache-2.0 or ISC) | Bindings to the AWS-LC C library | 154 million (whole crate) |
| `oqs` | 0.11.0 | not declared | MIT or Apache-2.0 | Bindings to liboqs (C) | 219,000 |
| `pqcrypto-mlkem` | 0.1.1 | not declared | MIT or Apache-2.0 | Bindings to PQClean (C) | 141,000 |
| `pqcrypto-kyber` | 0.8.1 | not declared | MIT or Apache-2.0 | Bindings to PQClean Kyber Round 3 (C) | 161,000 |

kyberlib is the least used of the seven by four orders of magnitude. If
adoption is what your review weighs, `ml-kem` or `aws-lc-rs` is the safer
choice.

## Where is kyberlib strongest?

In evidence you can check without asking anyone:

- **Conformance.** All 180 NIST ACVP vectors as a required CI check, plus
  Wycheproof, the C2SP CCTV vectors (2,595 modulus-check keys) and Go's
  10,000-vector accumulated test. See [features](/features/#nist-acvp-conformance).
- **Timing.** A full dudect run per release, an assembly check for
  branches on x86_64 and aarch64, a Valgrind check at every optimisation
  level and a CI guard against division on secret values. See
  [benchmarks](/benchmarks/#is-decapsulation-constant-time).
- **Speed.** From 0.0.26, AVX2 and AVX-512 kernels on x86_64 and NEON and
  SHA-3 kernels on aarch64 made kyberlib faster than `ml-kem` 0.3.8 at
  every operation the white paper times. See
  [benchmarks](/benchmarks/#how-does-it-compare-with-ml-kem).
- **Memory safety.** `#![forbid(unsafe_code)]` in every build of the core,
  a weekly Miri sweep including a big-endian target, and fuzzing with a
  nightly soak. The SIMD kernels' `unsafe` code is kept in one crate,
  `kyberlib-simd`, behind a safe API; the default `simd` feature can be
  turned off to leave it out.
- **Releases.** A cosign signature, SLSA provenance, SBOMs, a CycloneDX
  cryptography bill of materials and checksums on every GitHub release.
  See [verifying a release](/security/#verifying-a-release).

## Where is kyberlib weaker?

- **No audit yet.** A third-party audit gates version 1.0; until then the
  [security page](/security/) labels each claim by its evidence.
- **Only measured against `ml-kem`.** No benchmark against `libcrux-ml-kem`
  or `aws-lc-rs` has been run, so how kyberlib compares with them is not
  known ([benchmarks](/benchmarks/)).
- **One maintainer.** Every change is reviewed and merged by the same
  person; there is no second reviewer yet.
- **Two crates unpublished.** The TLS hybrids and PKCS#8 encoding live in
  the repository but stay off crates.io until the audit closes.

## How was this checked?

Facts about kyberlib come from its repository and CI. Versions, MSRV,
licences and downloads come from the crates.io API on the date above.
Statements about other crates' capabilities come from their own
documentation; check each crate's current release before you decide. The
repository keeps a longer
[capability matrix](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/COMPARISON.md),
refreshed with each release. If you find a stale or wrong claim, [tell
us](/contact/).
