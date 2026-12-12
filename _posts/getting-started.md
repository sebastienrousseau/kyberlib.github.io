---
name: "kyberlib"
short_name: "kyberlib"
title: "Getting started with kyberlib: ML-KEM key exchange in Rust"
description: "Add kyberlib to a Rust project and agree a 32-byte post-quantum shared secret with FIPS 203 ML-KEM-768: install, key generation, encapsulation and no_std."
keywords: "kyberlib getting started, ML-KEM Rust example, cargo add kyberlib, no_std ML-KEM"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Getting started"
headline: "Your first ML-KEM key exchange"
lead: "From an empty Rust project to two matching shared secrets in one file."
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-getting-started-0.0.25.png"
breadcrumb_name: "Getting started"
photo: "https://cloudcdn.pro/kyberlib/v1/images/quantum-white-nelyubova"
photo_alt: "A white quantum computer render with copper rings, framed by a circular chamber"
---
## What do I need?

Rust 1.89 or newer: kyberlib's declared minimum supported Rust version, which
a CI job checks on every pull request. CI runs the test suite on Linux, macOS
and Windows.

## How do I add it?

```bash
cargo add kyberlib
cargo add rand@0.8
```

or in `Cargo.toml`:

```toml
[dependencies]
kyberlib = "0.0.25"
rand = "0.8"
```

kyberlib itself depends only on `rand_core`'s traits; `rand` is here for
`rand::thread_rng()` in the example below. Any generator implementing
`rand_core::CryptoRng + RngCore` works.

## How do I agree on a shared secret?

```rust
use kyberlib::{KemCore, MlKem768};

fn main() -> Result<(), kyberlib::KyberLibError> {
    let mut rng = rand::thread_rng();

    // The receiver generates a key pair and publishes `ek`.
    let (dk, ek) = MlKem768::generate(&mut rng)?;

    // The sender encapsulates against `ek` and sends `ct`.
    let (ct, ss_sender) = ek.encapsulate(&mut rng)?;

    // The receiver decapsulates `ct` with its secret key.
    let ss_receiver = dk.decapsulate(&ct);

    assert_eq!(ss_sender, ss_receiver);
    Ok(())
}
```

`ek` is the 1,184-byte encapsulation (public) key, `ct` the 1,088-byte
ciphertext, and both shared secrets are the same 32 bytes. Use the shared
secret as key material, for example as input to a key-derivation function,
rather than as a message.

## How do I send keys over the wire?

`as_bytes()` gives the fixed-size byte array, and `try_from_slice` reads one
back, refusing input of the wrong length:

```rust
use kyberlib::MlKem768EncapKey;

let wire_bytes = ek.as_bytes().to_vec();
let ek = MlKem768EncapKey::try_from_slice(&wire_bytes)?;
// Err(KyberLibError::InvalidLength) unless exactly 1,184 bytes.
```

## How do I choose a parameter set?

Swap the type: `MlKem512`, `MlKem768` or `MlKem1024`. All three implement
`KemCore`, so the calls above stay the same. The
[API guide](/guide/#parameter-sets) lists their sizes and security
categories.

## How do I build for an embedded target?

Turn off the default features and supply your own random-number generator:

```toml
[dependencies]
kyberlib = { version = "0.0.25", default-features = false }
```

The crate then builds without `std` but still needs `alloc`. See
[no_std and embedded targets](/features/#no-std-and-embedded-targets).

## Where next?

- The [API guide](/guide/) for the types, the legacy functions and
  the Cargo features.
- The [migration guide](/migration/) if you are coming from kyberlib 0.0.6 or
  another ML-KEM crate.
- The full API reference on [docs.rs](https://docs.rs/kyberlib).
