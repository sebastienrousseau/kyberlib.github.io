---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib benchmarks: ML-KEM-768 timings and dudect results"
description: "Measured ML-KEM-768 timings for kyberlib 0.0.26 and 0.0.27 on one pinned core, the release regression check, and the dudect constant-time test results."
keywords: "kyberlib benchmark, ML-KEM-768 performance, Rust ML-KEM speed, dudect"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Performance"
headline: "ML-KEM-768 timings for kyberlib 0.0.26"
lead: "Measured on one pinned laptop core for the 0.0.26 release, with the 0.0.27 regression check against 0.0.26 and the dudect timing test."
nav_docs: "true"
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-benchmarks-0.0.27.png"
breadcrumb_name: "Benchmarks"
photo: "https://cloudcdn.pro/kyberlib/v1/images/chip-corbeel"
photo_alt: "A processor on a circuit board, tilted inside a glowing orange ring among copper spheres"
nav_benchmarks: "true"
---
## How fast is ML-KEM-768?

These figures come from the repository's
[docs/BENCHMARKS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/BENCHMARKS.md),
measured for kyberlib 0.0.26 on 16 December 2026 with full Criterion windows
(100 samples), with the default features: the `kyberlib-simd` AVX2 and
AVX-512 kernels and the typed keys' cache. Each is the Criterion mean time
per operation, the centre of the 95% confidence interval; lower is better.
0.0.27 changed no library code, and its regression check below finds the
same times within 2%.

| Operation | Typed `KemCore` API | Legacy free functions |
| :--- | ---: | ---: |
| Key generation | 10.59 µs | 24.90 µs |
| Encapsulation | 3.10 µs | 16.86 µs |
| Decapsulation, valid ciphertext | 7.29 µs | 18.19 µs |
| Decapsulation, tampered ciphertext | not measured | 18.11 µs |

A full handshake through the typed API (key generation, encapsulation and
decapsulation) took 21.07 µs, about 47,460 handshakes per second on one core.
The typed keys keep the expanded matrix and the hash of the encapsulation
key, so encapsulation and decapsulation skip work the legacy functions redo
on every call. Criterion times valid and tampered decapsulation in separate
runs, so their 0.09 µs difference is not a timing-leak test; the dudect test
below interleaves the two and finds no difference.

## What machine was that?

| Component | Setting |
| :--- | :--- |
| **CPU** | AMD Ryzen AI 9 HX 370, core 6, a compact Zen 5c core (3.29 GHz maximum), pinned with `taskset -c 6` (core 4 up to 0.0.25) |
| **Memory** | 16 GiB |
| **Operating system** | Linux 7.3.8, `performance` governor, boost on |
| **Toolchain** | rustc 1.100.1 |
| **Backend** | Default features plus `benchmarking`: the `kyberlib-simd` kernels, AVX2 and AVX-512 on this CPU |

These are not peak-performance figures: the same chip's full Zen 5 cores run
at up to 5.16 GHz. The host stays the same from release to release so that
each release is compared like with like.

## How does it compare with `ml-kem`?

The [white paper](https://github.com/sebastienrousseau/kyberlib/tree/main/paper)
times kyberlib 0.0.26 against RustCrypto's `ml-kem` 0.3.8 in one Criterion
run on one of this chip's full Zen 5 cores (5.16 GHz maximum), both crates
with their default features, so both keep the expanded matrix in each key.
Comparing medians, kyberlib took 0.65 to 0.94 times `ml-kem`'s time for key
generation, encapsulation and decapsulation in all three parameter sets. On
an Apple M1 Pro, with the NEON and SHA-3 kernels and no core pinning, the
ratio was 0.81 to 1.00. No other crate has been timed on these machines.

## Did 0.0.27 get slower?

No. Before each release, the previous tag is benchmarked as a baseline on the
same core, and the release fails if any operation is more than 5% slower with
its whole 95% confidence interval on the slow side. For 0.0.27 against
0.0.26, all seventeen benchmarks were within the gate, every mean change
between -1.36% and +1.98%. 0.0.27 changed no library code, so these are
run-to-run noise, not a speed-up or a slowdown. The full table is in
[docs/BENCHMARKS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/BENCHMARKS.md).

For 0.0.26, the release that brought the SIMD kernels, all eight benchmarks
shared with 0.0.25 were faster, by 28.67% to 91.35%.

## Is decapsulation constant time?

The repository tests it with dudect, which runs Welch's t-test on two timing
distributions (Reparaz, Balasch and Verbauwhede, eprint 2016/1123). The
release gate fails when the largest |t| reaches 4.5, and each release's full
run is committed under
[docs/audits/dudect](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/audits/dudect).
The 0.0.27 run, at least 200,000 samples per class on a pinned core:

| Test | Largest \|t\| | Result |
| :--- | ---: | :--- |
| Decapsulation with real key pairs | 1.44 | Pass |
| Valid against invalid ciphertexts | 1.70 | Pass |
| Valid against invalid ciphertexts, typed keys (cache and SIMD) | 2.11 | Pass |

The third test, added in 0.0.26, measures the path most callers now take.
A separate full run of the aarch64 kernels on an Apple M1 Pro also passes
(largest |t| 2.52, not pinned). The runs used a laptop core with boost on,
not an isolated host; a rerun on an isolated core with boost off is still
required before version 1.0. A passing dudect run is evidence, not a proof.
CI runners are too noisy for this test, so it runs on the reference host
before each release. The [security page](/security/) sets this result beside
the other constant-time evidence and says what each piece covers.

## How do I reproduce them?

From a clone of the repository:

```bash
make bench                # Criterion benchmarks, with an HTML report
cargo xtask dudect quick  # the constant-time check, 5,000 samples per class
cargo xtask dudect full   # the release gate, 200,000 samples per class
```

New to kyberlib? [Getting started](/getting-started/) runs your first key
exchange, and the [features page](/features/) says how each claim is tested.
