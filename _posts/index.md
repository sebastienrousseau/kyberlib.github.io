---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib: FIPS 203 ML-KEM post-quantum key exchange in Rust"
description: "kyberlib is a pure-Rust FIPS 203 ML-KEM library (512, 768, 1024) for post-quantum key exchange, passing all 180 NIST ACVP vectors, for std, no_std and Wasm."
keywords: "kyberlib, ML-KEM, FIPS 203, CRYSTALS-Kyber, post-quantum cryptography, Rust, key encapsulation, no_std, WebAssembly"
author: "Sebastien Rousseau"
date: "2026-10-26"
layout: "index"
language: "en-GB"
schema: "page"
changefreq: "weekly"
eyebrow: "kyberlib"
headline: "Quantum-safe key exchange."
lead: "kyberlib brings FIPS 203 ML-KEM, NIST’s post-quantum standard, to Rust. Two programs agree a secret key that a quantum computer cannot recover. Free, open source, and checked against every NIST test vector."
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
form_origin: "https://formspree.io"
features_heading: "Six promises."
feature_1_title: "FIPS 203 ML-KEM"
feature_1_text: "ML-KEM-512, ML-KEM-768 and ML-KEM-1024, the key-encapsulation mechanism NIST standardised from CRYSTALS-Kyber, behind one KemCore trait."
feature_1_anchor: "fips-203-ml-kem"
feature_1_link: "How the API is shaped"
feature_2_title: "NIST ACVP conformance"
feature_2_text: "All 180 key-generation, encapsulation and decapsulation vectors from NIST's ACVP server pass byte for byte, across the three parameter sets."
feature_2_anchor: "nist-acvp-conformance"
feature_2_link: "How conformance is tested"
feature_3_title: "KyberSlash-clean arithmetic"
feature_3_text: "No division or remainder on secret-derived values. A script in CI fails the build if one is reintroduced."
feature_3_anchor: "kyberslash-clean-arithmetic"
feature_3_link: "How timing leaks are kept out"
feature_4_title: "No unsafe code"
feature_4_text: "The core crate forbids unsafe code in every build, and no attribute inside it can lift the ban."
feature_4_anchor: "no-unsafe-code"
feature_4_link: "How unsafe is kept out"
feature_5_title: "Secret keys that clean up after themselves"
feature_5_text: "Decapsulation keys cannot be copied, are wiped from memory when dropped, and print as [REDACTED] in logs and panics."
feature_5_anchor: "secret-keys-that-clean-up-after-themselves"
feature_5_link: "How secrets are handled"
feature_6_title: "WebAssembly and no_std"
feature_6_text: "The core builds without the standard library for embedded targets, and kyberlib-wasm wraps it for browsers and JavaScript runtimes."
feature_6_anchor: "webassembly"
feature_6_link: "Where it runs"
highlights_id: "parameter-sets"
highlights_eyebrow: "Parameter sets"
highlights_heading: "Pick your security level."
highlights_lead: "All three share one trait, so switching is a one-word change. Sizes are in bytes."
highlight_1_tag: "NIST category 1"
highlight_1_title: "ML-KEM-512"
highlight_1_text: "Public key 800, secret key 1,632, ciphertext 768. The smallest keys and ciphertexts."
highlight_1_href: "guide/#parameter-sets"
highlight_1_link: "Compare the parameter sets"
highlight_2_tag: "NIST category 3"
highlight_2_title: "ML-KEM-768"
highlight_2_text: "Public key 1,184, secret key 2,400, ciphertext 1,088. The usual choice, and the one the legacy functions, kyberlib-wasm and X25519MLKEM768 use."
highlight_2_href: "guide/#parameter-sets"
highlight_2_link: "Compare the parameter sets"
highlight_3_tag: "NIST category 5"
highlight_3_title: "ML-KEM-1024"
highlight_3_text: "Public key 1,568, secret key 3,168, ciphertext 1,568. The highest security level."
highlight_3_href: "guide/#parameter-sets"
highlight_3_link: "Compare the parameter sets"
install_heading: "A shared secret in ten lines of Rust"
install_lead: "Add the crate, generate a key pair, encapsulate against the public key and decapsulate with the secret key. kyberlib 0.0.25 needs Rust 1.89 or newer."
install_label: "Ways to add kyberlib"
install_1: "cargo add kyberlib"
install_2: "cargo add kyberlib-wasm"
code_html: "<span class\u003d\"syn-keyword\">use</span> kyberlib::\u007bKemCore, MlKem768\u007d;\n\n<span class\u003d\"syn-keyword\">fn</span> <span class\u003d\"syn-function\">main</span>() -&gt; Result&lt;(), kyberlib::KyberLibError&gt; \u007b\n    <span class\u003d\"syn-keyword\">let mut</span> rng \u003d rand::<span class\u003d\"syn-function\">thread_rng</span>();\n    <span class\u003d\"syn-comment\">// Receiver: a key pair</span>\n    <span class\u003d\"syn-keyword\">let</span> (dk, ek) \u003d MlKem768::<span class\u003d\"syn-function\">generate</span>(&amp;<span class\u003d\"syn-keyword\">mut</span> rng)?;\n    <span class\u003d\"syn-comment\">// Sender: a ciphertext and its shared secret</span>\n    <span class\u003d\"syn-keyword\">let</span> (ct, ss_sender) \u003d ek.<span class\u003d\"syn-function\">encapsulate</span>(&amp;<span class\u003d\"syn-keyword\">mut</span> rng)?;\n    <span class\u003d\"syn-comment\">// Receiver: the same shared secret</span>\n    <span class\u003d\"syn-keyword\">let</span> ss_receiver \u003d dk.<span class\u003d\"syn-function\">decapsulate</span>(&amp;ct);\n    <span class\u003d\"syn-function\">assert_eq!</span>(ss_sender, ss_receiver);\n    Ok(())\n\u007d"
trust_heading: "Built to be checked, not taken on trust"
trust_lead: "kyberlib publishes its threat model, its constant-time claims function by function, and the checks behind them."
trust_text: "kyberlib has not had a third-party audit yet; version 1.0 will not be tagged until one is complete. The audit request for proposals and the materials package are in the repository."
trust_cta: "Read the security model"
metric_1_label: "NIST ACVP vectors"
metric_1_value: "180 / 180"
metric_2_label: "Release signing"
metric_2_value: "Keyless cosign"
metric_3_label: "Build provenance"
metric_3_value: "SLSA attestation"
metric_4_label: "Cryptography bill of materials"
metric_4_value: "CycloneDX 1.6"
product_version: "0.0.25"
footer_independence: "kyberlib is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer."
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-home-0.0.25.png"
photo: "https://cloudcdn.pro/kyberlib/v1/images/quantum-nelyubova"
photo_alt: "A quantum computer render: gold-ringed stages and silver wiring hanging in the dark"
headline_muted: "In ten lines of Rust."
spec_line: "ML-KEM-512 · 768 · 1024 · std, no_std + alloc and WebAssembly · Apache-2.0 or MIT"
hero_link: "Reviewing it for a bank? See the evidence"
hero_link_href: "for-banks/"
demo_gif: "https://cloudcdn.pro/kyberlib/v1/images/demo-0.0.25.gif"
demo_width: "1200"
demo_height: "640"
demo_eyebrow: "See it run"
demo_heading: "One key exchange, then 180 NIST vectors."
demo_lead: "Recorded from the kyberlib repository at 0.0.25: an ML-KEM-768 round trip with the typed API, then the NIST ACVP suite for all three parameter sets."
demo_alt: "A terminal running cargo run --example typed_kem, which establishes a 32-byte ML-KEM-768 shared secret, then make acvp, which passes all 180 NIST ACVP vectors for ML-KEM-512, -768 and -1024"
demo_caption: "Rendered from the repository's demo recipe with make demo; the commands and their output are real."
features_heading_muted: "Each one tested."
features_lead: "Each tile opens its section on the features page, which says how the claim is tested and where it stops."
research_eyebrow: "From the maintainer"
research_heading: "Research behind the code."
research_lead: "kyberlib's maintainer works on post-quantum readiness for payments as a member of the EPAA Quantum-Safe Working Group. This is where that work is published."
research_1_tag: "EPAA white paper · September 2025"
research_1_title: "Quantum-Safe Payments: Why the Payments Industry Must Act Now"
research_1_text: "The structural threat quantum computing poses to payment rails, and the case for coordinated action across the industry."
research_1_href: "https://emergingpaymentsasia.org/wp-content/uploads/2026/11/Quantum-Safe-Payments-Why-the-Payments-Industry-Must-Act-Now-updated.pdf"
research_1_link: "Read the white paper (PDF)"
research_2_tag: "EPAA · November 2026"
research_2_title: "From Awareness to Action"
research_2_text: "What quantum-safe readiness requires now: an accountable executive, a limited first assessment and one payment flow traced end to end."
research_2_href: "https://emergingpaymentsasia.org/wp-content/uploads/2026/11/From-Awareness-to-Action-What-Quantum-Safe-Readiness-Requires-Now.pdf"
research_2_link: "Read the paper (PDF)"
research_3_tag: "Banking On Quantum"
research_3_title: "Post-quantum analysis for banks"
research_3_text: "NIST IR 8547, composite ML-DSA, Shor's algorithm resource estimates and what UK regulators expect, written for banks and payment teams."
research_3_href: "/why/#further-reading"
research_3_link: "Read the articles"
pillars_eyebrow: "What reviewers check first"
pillars_heading: "Evidence first."
pillars_heading_muted: "Claims second."
pillars_lead: "Every claim on this site links to a check that runs in CI or a record kept with each release."
pillar_1_photo: "https://cloudcdn.pro/kyberlib/v1/images/chip-chosen-soul"
pillar_1_alt: "A glass processor glowing blue on a dark grid of circuitry, rendered in 3D"
pillar_1_title: "Threat model and audit status"
pillar_1_text: "What kyberlib defends against, what it does not, the evidence behind each constant-time claim, and an honest answer on the audit: not done yet."
pillar_1_href: "security/"
pillar_1_link: "Read the security page"
pillar_2_photo: "https://cloudcdn.pro/kyberlib/v1/images/chip-corbeel"
pillar_2_alt: "A processor on a circuit board, tilted inside a glowing orange ring among copper spheres"
pillar_2_title: "Measured, not estimated"
pillar_2_text: "ML-KEM-768 timings for 0.0.25 on one pinned core, a release gate that fails on a slowdown above 5%, and the dudect timing test."
pillar_2_href: "benchmarks/"
pillar_2_link: "See the benchmarks"
pillar_3_photo: "https://cloudcdn.pro/kyberlib/v1/images/dune-olah"
pillar_3_alt: "A single sand dune under a deep blue night sky"
pillar_3_title: "Signed, attested releases"
pillar_3_text: "Each GitHub release attaches the crate with a keyless cosign signature, SLSA build provenance, a CycloneDX cryptography bill of materials and checksums."
pillar_3_href: "security/#verifying-a-release"
pillar_3_link: "Verify a release"
hero_cta_2: "Why kyberlib?"
hero_cta_2_href: "why/"
hl_heading: "Get the highlights."
hl_1_value: "180/180"
hl_1_text: "NIST ACVP test vectors pass, byte for byte."
hl_2_value: "117 µs"
hl_2_text: "A full ML-KEM-768 key exchange on one CPU core."
hl_3_value: "0"
hl_3_text: "Lines of unsafe code in the core crate."
hl_4_value: "3"
hl_4_text: "NIST security levels behind one typed API."
hl_5_value: "Free"
hl_5_text: "Apache-2.0 or MIT. No account, no telemetry."
how_eyebrow: "How it works"
how_heading: "Three calls."
how_heading_muted: "One shared secret."
how_lead: "ML-KEM replaces the RSA or elliptic-curve step that agrees a session key. The rest of your protocol stays the same."
how_1_title: "Generate"
how_1_text: "The receiver makes a key pair and shares the 1,184-byte public key."
how_1_code: "MlKem768::generate(&mut rng)"
how_2_title: "Encapsulate"
how_2_text: "The sender turns that public key into a 32-byte shared secret and a 1,088-byte ciphertext, and sends the ciphertext."
how_2_code: "ek.encapsulate(&mut rng)"
how_3_title: "Decapsulate"
how_3_text: "The receiver opens the ciphertext with its secret key and gets the same 32 bytes."
how_3_code: "dk.decapsulate(&ct)"
how_note: "Use the 32 bytes as the key for AES-GCM or ChaCha20-Poly1305. Sizes are for ML-KEM-768."
whynow_photo: "https://cloudcdn.pro/kyberlib/v1/images/london-davies"
whynow_alt: "An aerial view of London: Tower Bridge and the Thames winding east to Canary Wharf"
whynow_eyebrow: "Why now"
whynow_heading: "Recorded today. Decrypted tomorrow."
whynow_text: "Traffic encrypted with today’s key exchange can be stored now and read once a large quantum computer exists. Regulators have set the dates to move."
whynow_1_year: "2028"
whynow_1_text: "UK: discovery done and a migration plan in place"
whynow_2_year: "2031"
whynow_2_text: "UK: highest-priority migrations complete"
whynow_3_year: "2035"
whynow_3_text: "UK: migration complete"
whynow_cta: "Why kyberlib?"
highlight_2_badge: "Recommended"
---
## What is kyberlib?

kyberlib is a free, open-source Rust library that implements **FIPS 203
ML-KEM**, the post-quantum key-encapsulation mechanism NIST published in
August 2024 as the standardised form of CRYSTALS-Kyber. Two parties use it to
agree on a 32-byte shared secret: the receiver generates a key pair, the sender
encapsulates a secret against the public key, and the receiver decapsulates
the ciphertext to recover the same secret. It supports ML-KEM-512,
ML-KEM-768 and ML-KEM-1024, builds with or without the Rust standard library,
and is dual-licensed under Apache-2.0 or MIT.

## The kyberlib ecosystem

kyberlib is one library and the tools built around it, all at version
0.0.25. `kyberlib` and `kyberlib-wasm` are on crates.io.
`kyberlib-hybrid` and `kyberlib-pkcs8` are complete but stay
unpublished until the third-party audit. The CLI, the C library and the
two SDKs are experimental previews: built from source, not published,
and smaller than the library, as each row says.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [`kyberlib`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib) | FIPS 203 ML-KEM-512, -768 and -1024; typed `KemCore` API; optional `fips` backend. On crates.io | Any Rust program that needs post-quantum key exchange |
| [`kyberlib-wasm`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib-wasm) | `wasm-bindgen` bindings for ML-KEM-768. On crates.io; no npm package | Browsers, Node.js, Deno, Cloudflare Workers |
| [`kyberlib-hybrid`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib-hybrid) | RFC 10024 TLS hybrid groups X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024, and the X-Wing KEM. Unpublished until the audit | TLS stacks; HPKE-style protocols that need one hybrid secret |
| [`kyberlib-pkcs8`](https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib-pkcs8) | RFC 9935 PKCS#8, SubjectPublicKeyInfo and PEM, including encrypted PKCS#8. Unpublished until the audit | Key files that OpenSSL 3.5 reads and writes |
| [`kyberlib-cli`](https://github.com/sebastienrousseau/kyberlib-cli) | Experimental preview: runs an ML-KEM-768 round trip, and all three parameter sets in an interactive terminal UI. Build from source | Trying kyberlib from a terminal |
| [`kyberlib-c`](https://github.com/sebastienrousseau/kyberlib-c) | Experimental preview: a C ABI with one function, which checks that an ML-KEM-768 encapsulation key is 1,184 bytes long (no FIPS 203 modulus check yet). Build from source | Early C integration testing |
| [`kyberlib-sdk-python`](https://github.com/sebastienrousseau/kyberlib-sdk-python) | Experimental preview: checks ML-KEM-768 key lengths in pure Python; it does not call kyberlib yet. Build from source | Following the Python API as it takes shape |
| [`kyberlib-sdk-typescript`](https://github.com/sebastienrousseau/kyberlib-sdk-typescript) | Experimental preview: checks ML-KEM-768 key lengths in TypeScript; it does not call `kyberlib-wasm` yet. Build from source | Following the TypeScript API as it takes shape |
| [kyberlib.com](https://kyberlib.com/) | Project website ([source](https://github.com/sebastienrousseau/kyberlib.github.io)) | Guides, security notes and the changelog |
| [docs.kyberlib.com](https://docs.kyberlib.com/kyberlib/index.html) | API reference for every crate in the workspace | Looking up types and functions |

## Is it CRYSTALS-Kyber or ML-KEM?

Both names describe the same family, but the bytes differ. Up to version
0.0.6, kyberlib implemented CRYSTALS-Kyber Round 3. Since 0.0.7 it implements
FIPS 203 ML-KEM, which changes the key-generation domain separator, the
encapsulation pre-hash and the rejection key derivation. Keys, ciphertexts and
shared secrets from 0.0.6 do not work with 0.0.7 or later; the
[migration guide](/migration/) covers the change.

## Can I use it in production?

Read the [security page](/security/) first. kyberlib is pre-1.0 and has not
had a third-party audit: version 1.0 will not be tagged until one is
complete and its findings are fixed. kyberlib is not FIPS 140-3 validated,
and as a pure-Rust crate it cannot be on its own; its `fips` feature runs the
typed API inside the AWS-LC FIPS module instead. Run 0.0.19 or later: it
fixed secret-dependent branches that the compiler could produce in earlier
versions. The [FAQ](/faqs/) lists the cases where a different library fits
better today.

## Who makes it?

kyberlib is written by [Sebastien Rousseau](https://sebastienrousseau.com/)
and its contributors. The source, the issue tracker and every release are on
[GitHub](https://github.com/sebastienrousseau/kyberlib); the crates are on
[crates.io](https://crates.io/crates/kyberlib). Read more on the
[about page](/about/).
