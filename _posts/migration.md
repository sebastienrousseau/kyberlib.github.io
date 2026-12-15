---
name: "kyberlib"
short_name: "kyberlib"
title: "Upgrade to kyberlib 0.0.25 from 0.0.6 or other ML-KEM crates"
description: "How to move to kyberlib 0.0.25: from CRYSTALS-Kyber Round 3 in 0.0.6 to FIPS 203 ML-KEM, the API changes since 0.0.7, and switching from another Rust crate."
keywords: "kyberlib migration, CRYSTALS-Kyber to ML-KEM, pqcrypto-kyber migration, ml-kem crate alternative"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Moving to kyberlib's FIPS 203 API"
lead: "What breaks when you upgrade from kyberlib 0.0.6 or 0.0.11, and what to check when you switch from another crate."
nav_migration: "true"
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-migration-0.0.25.png"
breadcrumb_name: "Migration"
---
## From kyberlib 0.0.6 or earlier

**Regenerate every stored key.** Version 0.0.7 moved from CRYSTALS-Kyber
Round 3 to FIPS 203 ML-KEM, which adds a domain separator to key
generation, drops the hash of the encapsulation message, and replaces the
final key-derivation step and the rejection value with FIPS 203's. Secret keys, ciphertexts and shared secrets made
with 0.0.6 do not work with 0.0.7 or later, so both peers must move together.
The byte-level changes are in
[ADR 0001](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0001-fips203-migration.md).

```diff
 [dependencies]
-kyberlib = "0.0.6"
+kyberlib = "0.0.25"
```

The free functions still compile and now call the typed API. Moving to the
typed API is optional but recommended:

```diff
-let keys = kyberlib::keypair(&mut rng)?;
-let (ct, ss_a) = kyberlib::encapsulate(&keys.public, &mut rng)?;
-let ss_b = kyberlib::decapsulate(&ct, &keys.secret)?;
+let (dk, ek) = kyberlib::MlKem768::generate(&mut rng)?;
+let (ct, ss_a) = ek.encapsulate(&mut rng)?;
+let ss_b = dk.decapsulate(&ct);
```

Other changes in 0.0.7 that can break a build:

- `Keypair` is no longer `Copy`, so a secret key cannot be duplicated by
  accident; clone it explicitly where you really need two.
- `Keypair::import` overwrites the secret slice you pass with zeros once the
  import succeeds.
- The crate builds only as an `rlib`; WebAssembly builds moved to the
  separate `kyberlib-wasm` crate.
- The minimum Rust version was 1.74 in 0.0.7 and is 1.89 since 0.0.11; the
  crate uses the 2021 edition.

## From kyberlib 0.0.7 to 0.0.11

Keys, ciphertexts and shared secrets are unchanged, but 0.0.12 to 0.0.17
changed the API. Check these when you move to 0.0.17 or later:

- **The parameter-set features are gone (0.0.17).** Remove `kyber512`,
  `kyber768` and `kyber1024` from `Cargo.toml`: a build that names one fails
  to resolve. The legacy free functions are ML-KEM-768; use the typed API for
  ML-KEM-512 and ML-KEM-1024.
- **`Uake` and `Ake` moved to `kyberlib::hazmat::kex` (0.0.15)**, behind the
  `hazmat` feature, with their constants, message types and macros.
- **Public types are `#[non_exhaustive]` (0.0.15).** Struct literals and
  exhaustive matches on them no longer compile outside the crate; `Keypair`
  is the exception.
- **The `avx2` and `nasm` features and the `kyberlib-asm` crate are gone
  (0.0.16).** The AVX2 backend never compiled.
- **Encapsulation checks the key (0.0.12).** An encapsulation key whose
  coefficients are not reduced modulo q is now rejected with
  `KyberLibError::InvalidKey`, as FIPS 203 section 7.2 requires, and
  `try_from_slice` on a decapsulation key runs the section 7.3 hash check.

## From kyberlib 0.0.17 or later

Update the version in `Cargo.toml`; the release checklist records no
SemVer-breaking change to the core crate since 0.0.19. Do not stay on 0.0.18 or
earlier: 0.0.19 fixed secret-dependent branches the compiler could produce in
`poly_frommsg`, `cmov` and `verify`. 0.0.25 adds `try_decapsulate`, a strict
decapsulation for the `fips` backend that never falls back to pure Rust.

The full list, release by release, is in
[CHANGELOG.md](https://github.com/sebastienrousseau/kyberlib/blob/main/CHANGELOG.md).

## From another Rust ML-KEM crate

Not sure kyberlib is the right destination? The [crate comparison](/compare/)
says when each one wins. The repository's migration guide keeps side-by-side
snippets for
`RustCrypto/ml-kem`, `libcrux-ml-kem`, `pqcrypto-kyber` and `oqs`. The
kyberlib side is the same in every case:

```rust
use kyberlib::{KemCore, MlKem768};

let (dk, ek) = MlKem768::generate(&mut rng)?;
let (ct, ss_a) = ek.encapsulate(&mut rng)?;
let ss_b = dk.decapsulate(&ct);
```

Points to check when you switch:

- **Decapsulation returns no `Result`.** kyberlib applies implicit rejection,
  so an invalid ciphertext yields a pseudorandom secret instead of an error.
  Remove error handling around `decapsulate` rather than expecting it to fail.
- **Randomness is passed in.** `generate` and `encapsulate` take a generator
  implementing `rand_core::CryptoRng + RngCore`; kyberlib does not pick one.
- **Round 3 is not FIPS 203.** Keys and ciphertexts from a Kyber Round 3
  library, such as `pqcrypto-kyber`, are not byte-compatible with ML-KEM. Plan
  to regenerate them.
- **Key types are named per parameter set**: `MlKem768EncapKey`,
  `MlKem768DecapKey` and `MlKem768Ciphertext`, with 1,184, 2,400 and 1,088
  bytes.

For the exact lines to replace in each library, read
[docs/MIGRATION.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/MIGRATION.md)
in the repository, and check the other crate's documentation for its current
API. The [API guide](/guide/) lists every type and its size, and
[getting started](/getting-started/) has a complete program to test against.
