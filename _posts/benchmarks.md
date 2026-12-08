---
name: "kyberlib"
short_name: "kyberlib"
title: "ML-KEM-768 timings and constant-time check | kyberlib"
description: "Measured kyberlib ML-KEM-768 timings for key generation, encapsulation and decapsulation, the dudect constant-time results, and how to reproduce them."
keywords: "kyberlib benchmark, ML-KEM-768 performance, Rust ML-KEM speed, dudect"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Performance"
headline: "How long each operation takes"
lead: "Published measurements from the kyberlib repository, with the machine and release they came from."
nav_docs: "true"
brand_name: "kyberlib"
brand_id: "kyberlib"
logo_url: "/logo.svg"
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
author_same_as: "[\"https://github.com/sebastienrousseau\"]"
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
copyright_year: "2026"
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
---
## How fast is ML-KEM-768?

These are the figures published in the repository's
[docs/BENCHMARKS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/BENCHMARKS.md),
measured on kyberlib 0.0.7 with Criterion in quick mode (one sample window,
no plots), and not re-measured since. They are the mean time per operation;
lower is better.

| Operation | Typed `KemCore` API | Legacy free functions |
| :--- | ---: | ---: |
| Key generation | 22.91 µs | 22.58 µs |
| Encapsulation | 20.91 µs | 18.19 µs |
| Decapsulation, valid ciphertext | 19.93 µs | 19.85 µs |
| Decapsulation, tampered ciphertext | not measured | 19.61 µs |

A full handshake (key generation, encapsulation and decapsulation through
the typed API) took 66.99 µs, about 14,900 handshakes per second on one core.

## What machine was that?

| | |
| :--- | :--- |
| **CPU** | Apple M1 Pro (aarch64) |
| **Memory** | 16 GiB |
| **Operating system** | macOS 26.5 |
| **Toolchain** | rustc 1.95.0 |
| **Backend** | The pure-Rust implementation, the only one besides the optional `fips` backend |

Numbers on another machine or another release will differ. kyberlib has no
SIMD backend: the in-tree AVX2 code never compiled and was removed in 0.0.16,
and SIMD is planned through the libcrux backend.

## Is decapsulation constant time?

The repository tests it with dudect, which runs Welch's t-test on two timing
distributions; a statistic above 10 suggests a leak.

| Test | Largest t | Result |
| :--- | ---: | :--- |
| Valid against invalid ciphertexts | about 1.4 | Pass |
| Matching ciphertext against one from another key pair | about 1.8 | Pass |

CI runners are too noisy for this test, so the release process calls for
full runs on a quiet machine before each release.

## How do I reproduce them?

From a clone of the repository:

```bash
make bench                # Criterion benchmarks, with an HTML report
cargo xtask dudect quick  # the constant-time check, 5,000 samples per class
```
