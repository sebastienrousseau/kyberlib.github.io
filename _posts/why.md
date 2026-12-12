---
name: "kyberlib"
short_name: "kyberlib"
title: "Why kyberlib: the quantum risk, why act now, and what it costs"
description: "Why post-quantum key exchange matters now, what kyberlib does about it, what it costs (nothing) and how safe it is today, in plain English with every claim linked to its evidence."
keywords: "why kyberlib, post-quantum key exchange, harvest now decrypt later, ML-KEM, FIPS 203, PQC migration"
author: "Sebastien Rousseau"
date: "2026-12-12"
news_publication_date: "2026-12-12"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Why kyberlib"
headline: "Why kyberlib?"
lead: "The questions a decision-maker asks about post-quantum key exchange, answered in plain English with every claim linked to its evidence."
nav_banks: "true"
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-why-0.0.25.png"
breadcrumb_name: "Why kyberlib"
---

## What is the risk?

Most encrypted traffic today agrees its keys with RSA or elliptic-curve
key exchange. A large enough quantum computer would break both. Nobody has
built one yet, but an attacker can record encrypted traffic now and decrypt
it later, so data that must stay confidential for years is already at risk.
This is called "harvest now, decrypt later".

## Why act now?

NIST published ML-KEM, the post-quantum key-encapsulation standard, as
[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) in August 2024.
Governments have since set dates: the UK NCSC's
[migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)
run to 2028 for discovery and planning, 2031 for the highest-priority
migrations and 2035 for the rest, and the EU's
[coordinated roadmap](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography)
asks for critical infrastructure to move by the end of 2030. Migrations of
this size take years, which is why the plans start now.

## What does kyberlib do about it?

kyberlib implements ML-KEM in Rust, so a Rust program can agree a shared
secret that a quantum computer cannot recover.

- All three parameter sets, ML-KEM-512, -768 and -1024, behind one
  [typed API](/guide/).
- All 180 NIST ACVP test vectors pass, in CI on every change
  ([features](/features/#nist-acvp-conformance)).
- No unsafe code in the core crate, and no division on secret values
  ([security](/security/#which-functions-are-constant-time)).
- Runs on servers, embedded targets without the standard library, and in
  browsers through `kyberlib-wasm`.
- A `fips` feature keeps the same API and runs ML-KEM inside the AWS-LC
  FIPS module, for workloads that must use a validated module.
- Hybrid TLS groups from RFC 10024, such as X25519MLKEM768, in the
  `kyberlib-hybrid` crate, unpublished until the third-party audit.

## What does it cost?

Nothing. kyberlib is free and open source under the Apache License 2.0 or
the MIT licence, at your option. There is no paid tier, no account and no
telemetry; it runs inside your own process.

## Is it safe?

Read the evidence and judge for yourself; here is where it stands.

- kyberlib is pre-1.0 and **has not had a third-party audit**. Version 1.0
  will not be tagged until one is complete and its findings are fixed.
- It is **not FIPS 140-3 validated**; a pure-Rust crate cannot be on its
  own. The `fips` feature is the route where validation is required.
- Every release is signed, with build provenance and bills of materials you
  can [verify yourself](/for-banks/#evidence).
- Security problems are fixed in the open:
  [published advisories](https://github.com/sebastienrousseau/kyberlib/security/advisories)
  record what was found and which release fixed it. Run 0.0.19 or later.

## Who is behind it?

kyberlib's maintainer, [Sebastien Rousseau](https://sebastienrousseau.com/), is a member of the
[Emerging Payments Association Asia](https://emergingpaymentsasia.org/)
(EPAA) Quantum-Safe Working Group. The EPAA's white paper
[Quantum-Safe Payments: Why the Payments Industry Must Act Now](https://emergingpaymentsasia.org/wp-content/uploads/2026/11/Quantum-Safe-Payments-Why-the-Payments-Industry-Must-Act-Now-updated.pdf)
(September 2025, PDF) sets out the structural threat to payment rails, and
its follow-up
[From Awareness to Action: What Quantum-Safe Readiness Requires Now](https://emergingpaymentsasia.org/wp-content/uploads/2026/11/From-Awareness-to-Action-What-Quantum-Safe-Readiness-Requires-Now.pdf)
(November 2026, PDF) sets out what readiness requires: an accountable
executive, a limited first assessment and one payment flow traced end to
end. Summaries of both are on his site:
[the white paper](https://sebastienrousseau.com/2025-09-01-quantum-safe-payments-epaa/) and
[From Awareness to Action](https://sebastienrousseau.com/2026-11-16-quantum-safe-readiness-epaa/).

kyberlib is where that work becomes code: the key-establishment primitive a
payments migration needs, built to be checked rather than trusted.

## What is the next step?

- Developers: [add the crate and run a first key exchange](/getting-started/).
- Security, risk and procurement teams: [the evidence for a review](/for-banks/).
- Everyone: the [FAQ](/faqs/), including
  [when a different library fits better](/faqs/#when-should-i-use-a-different-library).

## Further reading

Post-quantum research and analysis by kyberlib's maintainer.

**Payments and regulation**

- [Quantum Risk Is a Programme, Not an Algorithm Swap, Say UK Regulators](https://sebastienrousseau.com/2026-11-27-uk-regulators-quantum-risk-programme/) (November 2026)
- [You Cannot Migrate What You Cannot Enumerate: the cryptographic bill of materials banks need](https://sebastienrousseau.com/2026-07-28-cryptographic-bill-of-materials-cbom-discovery-banks-2026/) (July 2026)
- [Quantum-Safe Payments: Why the Industry Must Act Now](https://sebastienrousseau.com/2025-09-01-quantum-safe-payments-epaa/) (EPAA, September 2025)
- [From Awareness to Action: What Quantum-Safe Readiness Requires Now](https://sebastienrousseau.com/2026-11-16-quantum-safe-readiness-epaa/) (EPAA, November 2026)

**Standards and the quantum threat**

- [Moving Off Quantum-Vulnerable Signatures: What NIST IR 8547 Says](https://sebastienrousseau.com/2026-11-19-nist-ir-8547-quantum-vulnerable-signatures/) (November 2026)
- [Composite ML-DSA: A Post-Quantum Hybrid as One Atomic Algorithm](https://sebastienrousseau.com/2026-11-23-composite-ml-dsa-rfc-10073/) (November 2026)
- [Shor on Cat Qubits: RSA-2048 in 1.25 Hours on 611,000 Qubits](https://sebastienrousseau.com/2026-11-25-shor-rsa-2048-cat-qubits/) (November 2026)
- [Quantum Thresholds Are Moving: 10,000-Qubit Shor Risk](https://sebastienrousseau.com/2026-04-11-quantum-thresholds-are-moving-again/) (April 2026)
- [Quantum Lattice Crypto: Bug in Chen's LWE Attack](https://sebastienrousseau.com/2024-04-22-bug-discovered-in-quantum-algorithm-for-lattice-based-crypto/) (April 2024), on the claimed quantum attack on the lattice problems ML-KEM rests on

**About kyberlib**

- [KyberLib and the Post-Quantum Banking Migration in 2026: From Standards to Code](https://sebastienrousseau.com/2026-06-12-kyberlib-post-quantum-banking-migration-standards-code-2026/) (June 2026)
- [Quantum Dawn for CIB: From KyberLib to a Quantum-Resilient Payments Stack](https://sebastienrousseau.com/2026-06-25-quantum-dawn-cib-kyberlib-quantum-resilient-payments-stack-2026/) (June 2026)
- [KyberLib: Rust CRYSTALS-Kyber for Post-Quantum](https://sebastienrousseau.com/2023-11-28-kyberlib-a-rust-powered-shield-against-quantum-threats/) (November 2023, the launch post, written for CRYSTALS-Kyber Round 3 before the move to FIPS 203)

Every article is on [sebastienrousseau.com/articles](https://sebastienrousseau.com/articles/), and the
post-quantum ones are also collected in the
[Banking On Quantum](https://news.bankingonquantum.com/) publication.
