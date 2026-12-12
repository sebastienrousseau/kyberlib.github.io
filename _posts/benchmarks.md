---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib benchmarks: ML-KEM-768 timings and dudect results"
description: "Measured ML-KEM-768 timings for kyberlib 0.0.25 in pure Rust on one pinned core, the release regression check, and the dudect constant-time test results."
keywords: "kyberlib benchmark, ML-KEM-768 performance, Rust ML-KEM speed, dudect"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Performance"
headline: "ML-KEM-768 timings for kyberlib 0.0.25"
lead: "Measured on one pinned laptop core for the 0.0.25 release, with the regression check against 0.0.24 and the dudect timing test."
nav_docs: "true"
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-benchmarks-0.0.25.png"
breadcrumb_name: "Benchmarks"
photo: "https://cloudcdn.pro/kyberlib/v1/images/signal-rousseau"
photo_alt: "A blue signal waveform sweeping across a pale background"
nav_benchmarks: "true"
---
## How fast is ML-KEM-768?

These figures come from the repository's
[docs/BENCHMARKS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/BENCHMARKS.md),
measured for kyberlib 0.0.25 on 12 December 2026 with full Criterion windows
(100 samples). Each is the Criterion mean time per operation, the centre of
the 95% confidence interval; lower is better.

| Operation | Typed `KemCore` API | Legacy free functions |
| :--- | ---: | ---: |
| Key generation | 35.69 µs | 34.32 µs |
| Encapsulation | 35.77 µs | 33.39 µs |
| Decapsulation, valid ciphertext | 39.41 µs | 39.21 µs |
| Decapsulation, tampered ciphertext | not measured | 39.19 µs |

A full handshake through the typed API (key generation, encapsulation and
decapsulation) took 116.92 µs, about 8,550 handshakes per second on one core.
Valid and tampered decapsulation differ by 0.02 µs (0.05%), as FIPS 203
implicit rejection requires; the dudect test below measures that properly.

## What machine was that?

| | |
| :--- | :--- |
| **CPU** | AMD Ryzen AI 9 HX 370, core 4, a compact Zen 5c core (3.29 GHz maximum), pinned with `taskset -c 4` |
| **Memory** | 16 GiB |
| **Operating system** | Linux 7.3.8, `performance` governor, boost on |
| **Toolchain** | rustc 1.100.1 |
| **Backend** | Pure Rust: default features plus `benchmarking` |

These are not peak-performance figures: the same chip's full Zen 5 cores run
at up to 5.16 GHz. The host stays the same from release to release so that
each release is compared like with like. kyberlib has no SIMD backend:
`aws-lc-rs` and `libcrux-ml-kem` have AVX2 and NEON paths and should be faster
on hosts with those instruction sets. No cross-crate benchmark has been run on
this host.

## Did 0.0.25 get slower?

No. Before each release, the previous tag is benchmarked as a baseline on the
same core, and the release fails if any operation is more than 5% slower with
its whole 95% confidence interval on the slow side. For 0.0.25 against
0.0.24 all eight benchmarks were within 5%, and every operation within 1.5%:

| Benchmark | Change from 0.0.24 |
| :--- | ---: |
| `legacy/keypair` | -0.61% |
| `legacy/encapsulate` | +0.70% |
| `legacy/decapsulate/valid` | -0.18% |
| `legacy/decapsulate/invalid` | -0.07% |
| `typed/MlKem768::generate` | -0.57% |
| `typed/EncapKey::encapsulate` | -1.48% |
| `typed/DecapKey::decapsulate` | +0.14% |
| `handshake/MlKem768/full` | -1.16% |

The strict `try_decapsulate` path added in 0.0.25 is not in these
benchmarks.

## Is decapsulation constant time?

The repository tests it with dudect, which runs Welch's t-test on two timing
distributions (Reparaz, Balasch and Verbauwhede, eprint 2016/1123). The
release gate fails when the largest |t| reaches 4.5, and each release's full
run is committed under
[docs/audits/dudect](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/audits/dudect).
The 0.0.25 run, 200,000 samples per class on a pinned core:

| Test | Largest \|t\| | Result |
| :--- | ---: | :--- |
| Decapsulation with real key pairs | 2.06 | Pass |
| Valid against invalid ciphertexts | 2.70 | Pass |

The run used a laptop core with boost on, not an isolated host; a rerun on an
isolated core with boost off is still required before version 1.0. A passing
dudect run is evidence, not a proof. CI runners are too noisy for this test,
so it runs on the reference host before each release.

## How do I reproduce them?

From a clone of the repository:

```bash
make bench                # Criterion benchmarks, with an HTML report
cargo xtask dudect quick  # the constant-time check, 5,000 samples per class
cargo xtask dudect full   # the release gate, 200,000 samples per class
```
