---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib features: ML-KEM, ACVP checks and side channels"
description: "What kyberlib does: FIPS 203 ML-KEM in pure Rust with no unsafe code in the core, 180/180 NIST ACVP vectors, timing-leak guards, zeroised keys, no_std and WebAssembly."
keywords: "kyberlib features, ML-KEM-768, ML-KEM-1024, ACVP, KyberSlash, zeroize, no_std, wasm"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What kyberlib does, and where it stops"
lead: "Each section says what the feature is, how it is checked and what it does not cover yet."
nav_features: "true"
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-features-0.0.27.png"
breadcrumb_name: "Features"
photo: "https://cloudcdn.pro/kyberlib/v1/images/wafer-ockel"
photo_alt: "Close-up of a silicon wafer, its chips catching the light in iridescent colours"
---
## FIPS 203 ML-KEM

**kyberlib implements the three ML-KEM parameter sets defined in FIPS 203.**
Each one is a type, `MlKem512`, `MlKem768` or `MlKem1024`, and each implements
the sealed `KemCore` trait, so the parameter set is chosen where you call it
rather than by a Cargo feature, and all three can be used in the same build.

```rust
use kyberlib::{KemCore, MlKem1024};

let (dk, ek) = MlKem1024::generate(&mut rng)?;
let (ct, ss_sender) = ek.encapsulate(&mut rng)?;
let ss_receiver = dk.decapsulate(&ct);
assert_eq!(ss_sender, ss_receiver);
```

Decapsulation uses implicit rejection (FIPS 203, section 6.3): a tampered
ciphertext does not produce an error, it produces a pseudorandom shared
secret, so `decapsulate` returns no `Result` and never branches on whether
the ciphertext was valid. The older free functions `keypair`, `encapsulate`
and `decapsulate` still work and call the typed API; the
[API guide](/guide/#typed-api-and-legacy-functions) compares the two.

## NIST ACVP conformance

**All 180 functional test vectors from NIST's Automated Cryptographic
Validation Protocol pass.** The vectors come from
[usnistgov/ACVP-Server](https://github.com/usnistgov/ACVP-Server), are checked
into the repository with their SHA-256 sums, and are run by
`crates/kyberlib/tests/test_acvp.rs` in CI:

| Parameter set | Key generation | Encapsulation | Decapsulation |
| :--- | ---: | ---: | ---: |
| ML-KEM-512 | 25 / 25 | 25 / 25 | 10 / 10 |
| ML-KEM-768 | 25 / 25 | 25 / 25 | 10 / 10 |
| ML-KEM-1024 | 25 / 25 | 25 / 25 | 10 / 10 |

Run them yourself from a clone of the repository with `make acvp`. The 60
key-check vectors in the same corpus, which test whether malformed keys are
rejected, are not run by this harness yet; invalid keys are covered by other
suites run in CI: Wycheproof's ML-KEM vectors, C2SP CCTV's 2,595 invalid
encapsulation keys, and Go `crypto/mlkem`'s 10,000-vector accumulated test.

Passing ACVP vectors shows the output matches the standard byte for byte. It
is not a FIPS 140-3 validation, which a pure-Rust crate cannot obtain on its
own; see the [security page](/security/#fips-140-3).

## No unsafe code in the core

**The core crate compiles with `#![forbid(unsafe_code)]` in every build.**
The compiler rejects any `unsafe` block, and no inner attribute can lift the
ban. SIMD intrinsics need `unsafe`, so from 0.0.26 the AVX2, AVX-512, NEON and
SHA-3 kernels live in a separate crate, `kyberlib-simd`, which holds all of
the project's `unsafe` code behind a safe API. Each kernel checks the CPU
before it runs and leaves the work to the pure-Rust code when it cannot,
and each is tested against that code. The core calls it through the default
`simd` feature; build with `default-features = false` and without `simd` to
leave it out
([ADR 0011](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0011-kyberlib-simd.md)).

## KyberSlash-clean arithmetic

**No division or remainder operation runs on secret-derived values.**
KyberSlash (TCHES 2025) showed that a hardware divide on secret data leaks
timing. kyberlib reduces modulo `q` with Barrett multiply-and-shift instead.
The source review is recorded in
[ADR 0003](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0003-kyberslash-audit.md),
and `scripts/kyberslash-guard.sh` runs in CI on every pull request, failing
the build if a `/` or `%` against `KYBER_Q` appears in the source.

## Secret keys that clean up after themselves

**The type system handles secret hygiene for you.** Decapsulation keys
(`MlKem512DecapKey`, `MlKem768DecapKey`, `MlKem1024DecapKey`) are not `Copy`,
so an assignment cannot leave a stray copy on the stack. They and the
`SharedSecret` are `ZeroizeOnDrop`: their memory is overwritten when they go
out of scope. Their `Debug` output is redacted, so a log line or a panic
message cannot print the key:

```text
MlKem768DecapKey([REDACTED 2400 bytes])
SharedSecret([REDACTED 32 bytes])
```

Public keys and ciphertexts are not secret and stay `Copy`.

## `no_std` and embedded targets

**The core builds without the Rust standard library.** Turn off the default
features:

```toml
[dependencies]
kyberlib = { version = "0.0.27", default-features = false }
```

It still needs `alloc`. kyberlib never looks for randomness itself: every
function that needs it takes a caller-supplied generator implementing
`rand_core::CryptoRng + RngCore`, so on bare metal you pass your hardware
random-number generator. A CI job builds the crate this way on every pull
request.

## WebAssembly

**[kyberlib-wasm](https://crates.io/crates/kyberlib-wasm) wraps the library
with `wasm-bindgen`** for browsers and JavaScript runtimes. It exports
`keypair`, `encapsulate`, `decapsulate` and `sha3_256` (browsers' WebCrypto
has no SHA-3) plus `Keys`, `Kex` and `Params` classes, and is built with
`wasm-pack`:

```bash
git clone https://github.com/sebastienrousseau/kyberlib.git
cd kyberlib
wasm-pack build crates/kyberlib-wasm --release --target web
```

The WebAssembly bindings use ML-KEM-768. kyberlib-wasm is published on
crates.io; it is not on npm.

## Hybrid key exchange

**The `kyberlib-hybrid` crate implements the three TLS 1.3 hybrid groups**
of RFC 10024: X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024. The
X25519MLKEM768 and SecP256r1MLKEM768 groups are checked against rustls in both
directions; rustls has no combined SecP384r1MLKEM1024 group, so that one is
checked against its separate ECDH and ML-KEM parts. A client-side ML-KEM
failure is returned as `KyberLibError::Decapsulation`, which a TLS stack maps
to `internal_error` as RFC 10024 asks. It also
implements the X-Wing KEM from `draft-connolly-cfrg-xwing-kem-11`, checked
against the draft's test vectors. For X25519MLKEM768 the client share is
1,216 bytes, the server share 1,120 bytes, and the combined shared secret 64
bytes. The crate is complete but stays unpublished on crates.io until the
third-party audit; use it as a git or path dependency.

## Key files

**The `kyberlib-pkcs8` crate reads and writes ML-KEM keys as PKCS#8,
SubjectPublicKeyInfo and PEM** per RFC 9935, including password-encrypted
PKCS#8, byte for byte with OpenSSL 3.5. Like the hybrid crate, it is
unpublished until the audit.

## A FIPS 140-3 module when you need one

**The `fips` feature runs the typed ML-KEM API inside the AWS-LC FIPS
module** through `aws-lc-rs`, with the same API and key encodings. kyberlib
itself is not FIPS 140-3 validated and holds no certificate; whether your
build is covered by AWS-LC's certificate depends on the AWS-LC version and
your environment. Building it needs CMake, Go and a C compiler.

The ordinary `decapsulate` falls back to the pure-Rust code if the module
returns an error. New in 0.0.25, `try_decapsulate` on each typed
decapsulation key, and `kyberlib::fips::try_decapsulate::<P>` on raw bytes,
never leave the module: a key the module rejects or a failure inside it is
returned as `InvalidKey`, `Decapsulation` or `InvalidLength`, while a
tampered ciphertext of the right size still gets FIPS 203 implicit
rejection. Without `fips`, `try_decapsulate` always returns `Ok`. The
[security page](/security/#fips-140-3) explains what stays outside the
module.

## Signed releases

**The release workflow signs and attests what it publishes.** For each
release it builds the `.crate` file, signs it with keyless cosign (Fulcio and
Rekor, with no long-lived signing key), records SLSA build provenance with
GitHub artifact attestations, and attaches a CycloneDX 1.6 cryptography bill
of materials, which the release workflow validates, with CycloneDX SBOMs for
`kyberlib` and `kyberlib-wasm` and SHA-256 and SHA-512 sums. The
[security page](/security/#verifying-a-release) shows how to check a release.
