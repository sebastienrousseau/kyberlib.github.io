---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib API guide: ML-KEM parameter sets, types, features"
description: "The kyberlib API in one page: FIPS 203 ML-KEM-512, -768 and -1024 sizes, the typed KemCore API and legacy functions, Cargo features and the workspace crates."
keywords: "kyberlib api, KemCore, MlKem768, kyberlib cargo features, ML-KEM key sizes"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "API guide"
headline: "How the kyberlib API fits together"
lead: "The types, sizes and features you choose between, with the full reference on docs.rs."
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-guide-0.0.25.png"
breadcrumb_name: "API guide"
---
## Parameter sets

| Type | NIST security category | Module rank | Encapsulation key | Decapsulation key | Ciphertext | Shared secret |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `MlKem512` | 1 | 2 | 800 B | 1,632 B | 768 B | 32 B |
| `MlKem768` | 3 | 3 | 1,184 B | 2,400 B | 1,088 B | 32 B |
| `MlKem1024` | 5 | 4 | 1,568 B | 3,168 B | 1,568 B | 32 B |

Each type carries these sizes as constants, for example
`MlKem768::PUBLIC_KEY_BYTES` and `MlKem768::CIPHERTEXT_BYTES`, and an
`ALGORITHM_ID` string such as `"ML-KEM-768"`.

## Typed API and legacy functions

kyberlib has two surfaces over the same FIPS 203 code. New code should use the
typed one.

| Action | Typed `KemCore` API | Legacy free functions |
| :--- | :--- | :--- |
| Generate a key pair | `MlKem768::generate(&mut rng)?` | `kyberlib::keypair(&mut rng)?` |
| Encapsulate | `ek.encapsulate(&mut rng)?` | `kyberlib::encapsulate(&public, &mut rng)?` |
| Decapsulate | `dk.decapsulate(&ct)`, no `Result` | `kyberlib::decapsulate(&ct, &secret)?` |
| Secret key type | `MlKem768DecapKey`: not `Copy`, redacted `Debug` | `Keypair { public, secret }` byte arrays |

The typed API enforces secret hygiene in the types. The legacy functions take
and return raw byte arrays, which helps when migrating from 0.0.6 or
serialising, but the caller then owns the job of not copying or logging the
secret bytes. The legacy surface is ML-KEM-768 and stays for compatibility.

## Cargo features

| Feature | Default | What it does |
| :--- | :---: | :--- |
| `std` | yes | Adds `std::error::Error` for `KyberLibError`. Turn off for `no_std`. |
| `fips` | no | Runs the typed API inside the AWS-LC FIPS module through `aws-lc-rs`, and adds the strict `try_decapsulate` path. Turns on `std`. Needs CMake, Go and a C compiler. |
| `kem-traits` | no | Implements the RustCrypto `kem` 0.3 traits for `MlKem512`, `MlKem768` and `MlKem1024`, in `kyberlib::kem_traits`, for HPKE crates and other code written against them. |
| `hazmat` | no | Exposes the IND-CPA primitives under the KEM and the `Uake` and `Ake` key exchanges. Bypasses the Fujisaki-Okamoto transform: for research and testing only. |
| `90s`, `90s-fixslice` | no | Kyber Round 3's AES-CTR and SHA-2 variant. Not part of FIPS 203; kept for compatibility. |
| `verified` | no | Reserved for a `libcrux-ml-kem` backend. Enabling it does nothing yet. |

The parameter set is a type, not a feature: `MlKem512`, `MlKem768` and
`MlKem1024` work in every build. The `kyber512`, `kyber768` and `kyber1024`
features were removed in 0.0.17, and the `avx2` and `nasm` features in
0.0.16. WebAssembly bindings live in `kyberlib-wasm`, and secrets are always
zeroised, with no feature to turn on.

## Authenticated key exchange

`Uake` (the server is authenticated) and `Ake` (both sides are
authenticated) wrap the legacy surface in a key-exchange handshake. Since
0.0.15 they live in `kyberlib::hazmat::kex`, behind the `hazmat` feature,
because their authentication is implicit only: there is no key confirmation
or transcript binding, and neither protocol is standardised
([ADR 0008](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0008-kex-to-hazmat.md)).

```rust
use kyberlib::{hazmat::kex::Uake, keypair};

let mut alice = Uake::new();
let mut bob = Uake::new();
let bob_keys = keypair(&mut rng)?;

let client_init = alice.client_init(&bob_keys.public, &mut rng)?;
let server_send = bob.server_receive(client_init, &bob_keys.secret, &mut rng)?;
alice.client_confirm(server_send)?;

assert_eq!(alice.shared_secret, bob.shared_secret);
```

## Crates in the workspace

| Crate | What it is | On crates.io |
| :--- | :--- | :--- |
| `kyberlib` | The core library: FIPS 203 ML-KEM, `no_std` with `alloc` | [Yes](https://crates.io/crates/kyberlib) |
| `kyberlib-wasm` | `wasm-bindgen` bindings for browsers and JavaScript runtimes | [Yes](https://crates.io/crates/kyberlib-wasm) |
| `kyberlib-hybrid` | The RFC 10024 TLS 1.3 hybrid groups X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024, and the X-Wing KEM | Not until the audit |
| `kyberlib-pkcs8` | PKCS#8, SubjectPublicKeyInfo and PEM per RFC 9935, including encrypted PKCS#8 | Not until the audit |

## Where is the full reference?

Every public item is documented, which the crate enforces with
`#![deny(missing_docs)]`. The rendered reference is on
[docs.rs/kyberlib](https://docs.rs/kyberlib), the reference for every crate
in the workspace is on
[docs.kyberlib.com](https://docs.kyberlib.com/kyberlib/index.html), and the design decisions are in
the repository's
[architecture decision records](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/adr).
