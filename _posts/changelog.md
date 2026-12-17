---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib changelog: every release from 0.0.6 to 0.0.27"
description: "What changed in each kyberlib release, from CRYSTALS-Kyber Round 3 in 0.0.6 to FIPS 203 ML-KEM and the SIMD kernels of 0.0.26."
keywords: "kyberlib changelog, kyberlib releases, kyberlib 0.0.27, kyberlib 0.0.26, ML-KEM release notes"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "kyberlib releases, 0.0.6 to 0.0.27"
lead: "The releases since 0.0.6, summarised from the project's CHANGELOG.md. 0.0.8 has no recorded changes, and 0.0.12 to 0.0.16 were not published to crates.io: 0.0.17 ships their changes. Every version has a GitHub release."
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-changelog-0.0.27.png"
breadcrumb_name: "Changelog"
---
## 0.0.27, 17 December 2026

- **Documentation matches the SIMD release.** The README, the benchmarks
  notes, the architecture notes, the crate README, the `unsafe` comment
  in the code and the contribution guide still described 0.0.25: pure
  Rust, SIMD left to another backend, test vectors not yet on NIST ACVP.
  They now say where the `kyberlib-simd` kernels are and how the ACVP
  vectors run. No library code changed.
- The release regression check compares against 0.0.26, for all
  seventeen benchmarks.
- The full dudect run passes on all three tests (largest |t| 2.11
  against 4.5).
- `kyberlib-c`, `kyberlib-cli` and the Python and TypeScript SDKs are
  released at 0.0.27 and build on this release.

## 0.0.26, 16 December 2026

- **SIMD kernels in `kyberlib-simd`.** A new crate holds all of the
  project's `unsafe` code behind a safe API: Keccak, the NTT and its
  inverse, basemul, matrix sampling, the binomial samplers and
  compression, in AVX2 and AVX-512 on x86_64 and NEON and SHA-3 on
  aarch64. Each kernel checks the CPU first and is tested against the
  pure-Rust code, which runs when no kernel can. The core keeps
  `#![forbid(unsafe_code)]`; the default `simd` feature can be turned
  off, and `KYBERLIB_SIMD=off` caps the kernels at run time.
- **Typed keys cache their matrix.** The default `key-cache` feature
  keeps the expanded matrix and the hash of the encapsulation key in
  each typed key, so encapsulation and decapsulation skip that work.
  Each key grows by 6, 12 or 20 KiB.
- **Faster than `ml-kem` 0.3.8** at every timed operation on a Zen 5
  core. On the reference core each operation takes 28% to 91% less time
  than in 0.0.25, and a full ML-KEM-768 handshake 21.07 µs. See [benchmarks](/benchmarks/).
- `encapsulate_from_seed` on the typed encapsulation keys, so an RNG
  from any `rand` version can drive every operation.
- `make acvp` also runs NIST's 60 key-check vectors, 240 in all, and a
  differential test agrees with `ml-kem` byte for byte on 256 seeds per
  parameter set.
- Checks: KyberSlash in the compiled assembly for five targets, a
  repaired source guard that had matched nothing since 0.0.7, a
  Valgrind canary, and a third dudect bench on the typed keys. The
  x86_64 run passes (largest |t| 2.59 against 4.5), and so does a run
  of the aarch64 kernels on an Apple M1 Pro (2.52).
- Fixed: `barrett_reduce` overflowed `i16` for 2,285 inputs no caller
  reaches (a panic with overflow checks), found by the new Lean model.

## 0.0.25, 12 December 2026

- **Strict FIPS decapsulation.** `try_decapsulate` on `MlKem512DecapKey`,
  `MlKem768DecapKey` and `MlKem1024DecapKey`, and
  `kyberlib::fips::try_decapsulate::<P>` on raw bytes, never fall back to
  the pure-Rust code. With the `fips` feature, a key the AWS-LC module
  rejects or a failure inside it is returned as `InvalidKey`,
  `Decapsulation` or `InvalidLength`; a tampered ciphertext of the right
  size still gets FIPS 203 implicit rejection. Without `fips`,
  `try_decapsulate` always returns `Ok`. The infallible `decapsulate` keeps
  its fallback.
- **kyberlib-hybrid follows RFC 10024.** The X25519MLKEM768,
  SecP256r1MLKEM768 and SecP384r1MLKEM1024 clients decapsulate through the
  strict path, and a client-side ML-KEM failure is always
  `KyberLibError::Decapsulation` (`internal_error`), never the `InvalidKey`
  a bad peer share returns (`illegal_parameter`). The crate stays
  unpublished until the audit.
- **The release CBOM is valid CycloneDX 1.6**, with one cryptographic asset
  per parameter set, and the release workflow validates it.
- A full dudect run on this release passes (largest |t| 2.70 against the
  4.5 gate), and every benchmarked operation is within 1.5% of 0.0.24.
- Dependencies: 45 lockfile updates covered by imported cargo-vet audits,
  among them aws-lc-rs 1.20.0 and serde 1.0.230 in place of the yanked
  1.0.229; criterion 0.8.2 for the benchmarks.

## 0.0.24, 8 December 2026

No change to the library: `crates/kyberlib/src` is the same as in 0.0.23.

- Releases attach CycloneDX SBOMs for the crates on crates.io only,
  `kyberlib` and `kyberlib-wasm`, and fail if either is missing.
- The full Miri sweep, big-endian included, passed on the 0.0.23 release
  commit.

## 0.0.23, 7 December 2026

- Security: `kyberlib-hybrid` moves to x25519-dalek 3.0 with a
  curve25519-dalek floor of 5.1.0 (RUSTSEC-2026-0620), and the
  workspace's serde_json floor is 1.0.157 (RUSTSEC-2026-0649 and
  RUSTSEC-2026-0650; a dev-dependency only).
- A Valgrind memcheck job tracks secret RNG output through key
  generation, encapsulation and decapsulation at every optimisation
  level.
- The API reference moves to
  [docs.kyberlib.com](https://docs.kyberlib.com/kyberlib/index.html),
  served by Cloudflare Workers.
- Releases attach the SLSA provenance bundle
  (`kyberlib-<v>.crate.intoto.jsonl`), the cosign signature under its
  new name (`kyberlib-<v>.crate.sigstore.json`) and a CycloneDX SBOM for
  each crate, which releases up to 0.0.22 lacked.

## 0.0.22, 6 December 2026

- A full dudect run on this release passes (`max |t|` 1.95 against
  the 4.5 gate).
- The project holds the OpenSSF Best Practices passing badge.
- CI builds the dev container whenever it changes, which found and
  fixed a `postCreateCommand` failure for the `vscode` user.
- `sha2` 0.11.3 and `hybrid-array` 0.4.15.

## 0.0.21, 5 December 2026

- An optional `kem-traits` feature implements the RustCrypto `kem` 0.3
  traits (`Kem`, `Encapsulate`, `Decapsulate`, `Generate`, `FromSeed`)
  for ML-KEM-512, -768 and -1024, so kyberlib works with HPKE crates and
  other code written against those traits. Encapsulation keys import
  only through the FIPS 203 §7.2 modulus check.
- Every version from 0.0.1 has a signed tag and a GitHub release,
  including those that never reached crates.io, and the release
  workflow stops before publishing if the version is not exactly 0.0.1
  above the previous one.
- The devcontainer image is pinned by digest, and CI checks the
  wasm-pack download against its SHA-256.

## 0.0.20, 5 December 2026

- Every secret type now compares in constant time, as `SharedSecret`
  has since 0.0.19: the decapsulation keys, `Keypair`, the hazmat key
  exchanges and the `kyberlib-hybrid` shared secrets.
- A full dudect run finds no timing leak in decapsulation (`max |t|`
  1.78 against a 4.5 gate), and the release workflow refuses a tag
  without a passing run for its version.
- C2SP CCTV vectors (including all 2,595 invalid encapsulation keys) and
  Go `crypto/mlkem`'s 10,000-vector accumulated test run in CI.
- A nightly fuzz crash keeps its input and opens an issue.

## 0.0.19, 5 December 2026

- `SharedSecret` compares in constant time, through the same `verify`
  routine decapsulation uses, instead of a slice comparison that can stop
  at the first differing byte.
- **Security:** in 0.0.18 and earlier, the compiler could turn the secret
  masks in `poly_frommsg`, `cmov` and `verify` into secret-dependent branches
  or memory accesses at some optimisation levels. They now pass through a
  `core::hint::black_box` value barrier (the Clangover class of compiler
  issue, CVE-2024-37880), and CI counts the branches in their release
  assembly on x86-64 and AArch64.
- Wycheproof ML-KEM vectors for all three parameter sets run in CI next
  to the 180 NIST ACVP vectors; the old Round 3 known-answer harness,
  which predates FIPS 203, is removed.
- Fuzzing gains a seed corpus, PKCS#8 and hybrid targets, a 60-second
  check on every change and a nightly run.

## 0.0.18, 27 November 2026

- kyberlib no longer depends on `zeroize_derive` or `syn`: its `Zeroize`
  and `ZeroizeOnDrop` impls are written in the crate, so a dependent's
  lockfile no longer gains a proc-macro build of `syn` 2 through kyberlib.
  Every secret type is still zeroised on drop.

## 0.0.17, 27 November 2026

The first published release since 0.0.11, carrying the changes of 0.0.12
to 0.0.16. Several of them break a build; the
[migration guide](/migration/#from-kyberlib-0-0-7-to-0-0-11) lists what to
change.

- **Security:** kyberlib-pkcs8 no longer panics on a crafted encrypted key
  ([GHSA-ppxp-qw4c-43c9](https://github.com/sebastienrousseau/kyberlib/security/advisories/GHSA-ppxp-qw4c-43c9),
  low). Vulnerabilities are now reported through GitHub's private
  vulnerability reporting.
- **FIPS 203 input checks:** encapsulation rejects a key whose coefficients
  are not reduced modulo q, and decapsulation-key import runs the hash
  check (0.0.12).
- **New:** the `fips` feature runs ML-KEM inside the AWS-LC FIPS module;
  `KemCore::generate_from_seed`; the P-256 and P-384 TLS hybrids and X-Wing
  in kyberlib-hybrid; PKCS#8, SPKI and PEM key files, including encrypted
  PKCS#8, in kyberlib-pkcs8; `kyberlib::hash::{sha3_256, shake256}`.
- **Breaking:** the `kyber512`, `kyber768` and `kyber1024` features are
  removed; `Uake` and `Ake` moved to `kyberlib::hazmat::kex`; public types
  are `#[non_exhaustive]`; the AVX2 backend, the `avx2` and `nasm` features
  and the `kyberlib-asm` crate are removed.
- CI runs all 180 NIST ACVP vectors, and the core crate is
  `#![forbid(unsafe_code)]` in every build.

## 0.0.11, 26 October 2026

- **Security:** formatting a key or key-exchange state with `{:?}` no longer
  prints secret bytes
  ([GHSA-3g97-82p7-9p2w](https://github.com/sebastienrousseau/kyberlib/security/advisories/GHSA-3g97-82p7-9p2w)).
  `Keypair`, `Uake`, `Ake`, the Keccak and 90s AES states, and
  kyberlib-wasm's `Keys` and `Kex` now print `[REDACTED <n> bytes]`.
  Replace any long-term key that appears in existing logs.
- `Uake` and `Ake` now clear their secrets on drop.
- The minimum Rust version is now 1.89 (was 1.74).
- The `90s-fixslice` feature builds again.
- The signed artefacts (crate, cosign bundle, CBOM, checksums) are attached
  to the one release page, titled `kyberlib 0.0.11`.

## 0.0.10, 11 October 2026

- Dependency updates across the workspace, and refreshed GitHub Actions in
  CI and the release workflow.
- kyberlib and kyberlib-wasm 0.0.10 published on crates.io, with SLSA build
  provenance for the kyberlib crate.

## 0.0.9, 3 August 2026

- **Security:** replaced the `atty` dependency, pulled in by the
  constant-time benchmark harness, with a small compatibility crate built on
  the standard library's `IsTerminal`, removing RUSTSEC-2021-0145 from the
  dependency graph.
- Pinned `zeroize_derive` to 1.4.2 so the locked dependency graph still
  builds on Rust 1.74.

## 0.0.7, 22 May 2026

The release that moved kyberlib to FIPS 203 ML-KEM. Keys and ciphertexts from
0.0.6 do not work with it; see the [migration guide](/migration/).

- Implements FIPS 203 ML-KEM in place of CRYSTALS-Kyber Round 3.
- Declares Rust 1.74 as the minimum version and moves to the 2021 edition.
- Splits the project into a workspace, with WebAssembly bindings in the
  separate `kyberlib-wasm` crate.
- `Keypair` is no longer `Copy`, and secret material is zeroised on drop
  unconditionally.
- Removes the git dependency on `commons` and the unused `pqc_core`, `rlg`
  and `tokio` dependencies.
- Every public item is documented, enforced with `#![deny(missing_docs)]`.

## 0.0.6, 2024

CRYSTALS-Kyber Round 3 reference and AVX2 implementations, validated against
the Round 3 known-answer tests, dual-licensed under MIT and Apache-2.0.

## Where is the full history?

Every change is in
[CHANGELOG.md](https://github.com/sebastienrousseau/kyberlib/blob/main/CHANGELOG.md),
and the releases are on
[GitHub](https://github.com/sebastienrousseau/kyberlib/releases) and
[crates.io](https://crates.io/crates/kyberlib/versions).
