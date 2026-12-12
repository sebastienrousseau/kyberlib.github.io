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
