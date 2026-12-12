---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib for banks: what a post-quantum review needs"
description: "Free, open source and run inside your own process. The evidence your security, risk and procurement teams ask for about kyberlib, published with every release and checkable without a call."
keywords: "kyberlib for banks, post-quantum cryptography banks, ML-KEM risk review, PQC migration, DORA ICT third-party risk, FIPS 203 evidence"
author: "Sebastien Rousseau"
date: "2026-12-12"
news_publication_date: "2026-12-12"
layout: "for-banks"
photo: "https://cloudcdn.pro/kyberlib/v1/images/facade-martin"
photo_alt: "The stone columns and carved pediment of a classical bank building in Montreal, in black and white"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "For banks and regulated firms"
headline: "Everything your review needs, without a sales call"
lead: "kyberlib is free, open source and runs inside your own process. The evidence your security, risk and procurement teams ask for is published with every release, and you can check it without asking anyone."
nav_banks: "true"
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-for-banks-0.0.25.png"
breadcrumb_name: "For banks"
last_reviewed: "2026-12-12"
last_reviewed_label: "12 December 2026"
verify_owner: "sebastienrousseau"
verify_crate: "kyberlib"
verified_version: "0.0.25"
verified_note: "Run on 12 December 2026 against v0.0.25, the latest published release; each step passed as shown. The same steps work for every release from 0.0.23, as docs/VERIFYING.md in the repository describes."
evidence_eyebrow: "Evidence"
evidence_heading: "What a reviewer can check without asking us"
evidence_lead: "Every item resolves to an artefact you can fetch yourself. None of it needs a call, an NDA or our word for it."
evidence_1_label: "Conformance"
evidence_1_link: "NIST ACVP test vectors"
evidence_1_href: "https://github.com/sebastienrousseau/kyberlib/tree/main/crates/kyberlib/tests"
evidence_1_text: "All 180 key-generation, encapsulation and decapsulation vectors from NIST's ACVP server, for ML-KEM-512, -768 and -1024, run in CI on every change."
evidence_2_label: "Bill of materials"
evidence_2_link: "SBOMs and a cryptography BOM"
evidence_2_href: "https://github.com/sebastienrousseau/kyberlib/releases"
evidence_2_text: "CycloneDX 1.5 SBOMs for each published crate and a CycloneDX 1.6 cryptography bill of materials, attached to every release."
evidence_3_label: "Release integrity"
evidence_3_link: "Signed releases and checksums"
evidence_3_href: "https://github.com/sebastienrousseau/kyberlib/releases"
evidence_3_text: "Each release ships SHA256SUMS and SHA512SUMS and a keyless cosign signature for the crate. Tags are signed with the keys in KEYS.asc."
evidence_4_label: "Build provenance"
evidence_4_link: "SLSA attestations"
evidence_4_href: "https://github.com/sebastienrousseau/kyberlib/attestations"
evidence_4_text: "SLSA Level 3 build provenance for every release crate, in GitHub's attestation store and as a release asset."
evidence_5_label: "Supply-chain posture"
evidence_5_link: "OpenSSF Scorecard"
evidence_5_href: "https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/kyberlib"
evidence_5_text: "Scored every week. cargo deny and cargo vet run in CI, and the core crate has two runtime dependencies: rand_core and zeroize."
evidence_6_label: "Vulnerability reporting"
evidence_6_link: "security.txt"
evidence_6_href: "/.well-known/security.txt"
evidence_6_text: "An RFC 9116 disclosure route to GitHub's private vulnerability reporting, with the published security policy."
review_eyebrow: "For risk and procurement"
review_heading: "What a risk review asks."
review_heading_muted: "Where the answer is."
review_lead: "Each answer says how the software works and where its evidence is. None of it is a certification, and none of it replaces your own assessment."
review_1_q: "Is it FIPS 140-3 validated?"
review_1_a: "No. A pure-Rust crate cannot hold a certificate on its own. The fips feature runs the typed API inside the AWS-LC FIPS module; whether your build is covered depends on that module's certificate, its version and its tested environments."
review_1_href: "/security/#fips-140-3"
review_1_link: "FIPS 140-3"
review_2_q: "Has it been audited?"
review_2_a: "Not yet. No third-party audit has been done, and version 1.0 will not be tagged until one is complete and its findings are fixed. The request for proposals and the materials package are public."
review_2_href: "/security/#has-it-been-audited"
review_2_link: "Audit status"
review_3_q: "Does it leak secrets through timing?"
review_3_a: "Secret-dependent division and remainder are removed, and a CI script fails the build if one returns. The dudect run for 0.0.25 found a largest |t| of 2.70 against a 4.5 gate, on a pinned laptop core rather than an isolated host."
review_3_href: "/security/#which-functions-are-constant-time"
review_3_link: "Constant-time evidence"
review_4_q: "Where does key material go?"
review_4_a: "Nowhere. kyberlib is a library inside your process: it makes no network calls and has no telemetry. You supply the random-number generator; secret keys are wiped when dropped and print as [REDACTED]."
review_4_href: "/security/#what-does-kyberlib-defend-against"
review_4_link: "Threat model"
review_5_q: "Can we assess the software supply chain? (DORA ICT third-party risk)"
review_5_a: "SBOMs, a cryptography BOM, signed checksums, SLSA provenance and cosign signatures, all verifiable without contacting us. Dependencies are checked with cargo deny and cargo vet."
review_5_href: "#evidence"
review_5_link: "Evidence above"
review_6_q: "What if the maintainer stops?"
review_6_a: "The source is Apache-2.0 or MIT: you can build, run and fork it indefinitely. The project has one maintainer today, stated plainly in its governance, with the plan for a second."
review_6_href: "https://github.com/sebastienrousseau/kyberlib/blob/main/GOVERNANCE.md"
review_6_link: "Governance"
review_7_q: "How are vulnerabilities handled?"
review_7_a: "Private vulnerability reporting. The project aims to acknowledge a report within 48 hours, assign a severity within 7 days and fix critical issues within 30 days. Only the latest 0.0.x release receives fixes."
review_7_href: "#maintenance-policy"
review_7_link: "Maintenance policy"
---

kyberlib is free open-source software, dual-licensed Apache-2.0 or MIT,
maintained in a personal capacity. There is no paid tier, no sales team and
no one to call: what a bank's review needs is published, so the review can
be done without talking to anyone.

## Why now

Data encrypted today with classical key exchange can be recorded now and
decrypted once a large quantum computer exists, so long-lived payment and
customer data is already exposed. NIST published ML-KEM as
[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) in August 2024.

- The UK NCSC's
  [migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)
  ask organisations to finish discovery and a migration plan by 2028, the
  highest-priority migrations by 2031, and the whole migration by 2035.
- The EU's
  [coordinated implementation roadmap](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography)
  asks Member States to start the transition by the end of 2026, move
  critical infrastructure by the end of 2030, and as many systems as
  feasible by 2035.

kyberlib provides one piece of that migration: ML-KEM key establishment, and
in the unpublished `kyberlib-hybrid` crate the RFC 10024 TLS hybrid groups.
It is not a migration programme, and it does not inventory your
cryptography.

## Which parameter set fits

| Parameter set | NIST category | Typical use |
| :--- | :--- | :--- |
| ML-KEM-768 | 3 | The usual choice; the one inside the X25519MLKEM768 TLS group |
| ML-KEM-1024 | 5 | Where a policy asks for the highest category, such as CNSA 2.0 |
| ML-KEM-512 | 1 | The smallest keys and ciphertexts, where size matters most |

All three implement the same `KemCore` trait and can be used together in
one build.

## Maintenance policy

- Fixes, including security fixes, ship in the next 0.0.x release and
  arrive by upgrading. Only the latest published release receives security
  fixes; there is no long-term-support line at present.
- The project aims to acknowledge a security report within 48 hours,
  assign a severity within 7 days and fix critical issues within 30 days.
  These are aims, not guarantees.
- There is no SLA and no out-of-hours cover.
- Version 1.0 waits for a third-party audit.

## What this is not

No hosted service, no telemetry, no paid tier, no SLA and no certification.
kyberlib is not FIPS 140-3 validated and has not had a third-party audit.
Nothing on this page certifies kyberlib against any regulation, and none of
it replaces your own assessment.

## Need paid help?

kyberlib's licence lets any firm support it commercially. The project has no
commercial partners today.

## Contact

Report a vulnerability through
[security.txt](/.well-known/security.txt), which points to GitHub's private
vulnerability reporting. Ask everything else in
[GitHub issues](https://github.com/sebastienrousseau/kyberlib/issues) or
through the [contact page](/contact/).

## Further reading for your team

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

For the inventory step, the cryptography bill of materials attached to
every kyberlib release follows the approach in
[You Cannot Migrate What You Cannot Enumerate](https://sebastienrousseau.com/2026-07-28-cryptographic-bill-of-materials-cbom-discovery-banks-2026/).
More analysis is on the [Why kyberlib](/why/#further-reading) page and in
[Banking On Quantum](https://news.bankingonquantum.com/).

## Questions a review asks

**Will this be maintained in three years?**

kyberlib has been developed in the open since November 2023, with signed
releases, a published maintenance policy and a
[governance document](https://github.com/sebastienrousseau/kyberlib/blob/main/GOVERNANCE.md)
that states its single maintainer plainly. Under its permissive licence
anyone can fork it or support it.

**What does support cost?**

Nothing. There is no paid tier. The maintenance policy says what to expect,
and the licence lets any firm offer commercial support independently.

**Can we use it in production today?**

Read the [security page](/security/) first. kyberlib is pre-1.0 and has not
had a third-party audit. Where a validated module is required, the `fips`
feature keeps kyberlib's API and runs ML-KEM inside AWS-LC's FIPS module.
Run 0.0.19 or later: it fixed secret-dependent branches that the compiler
could produce in earlier versions.
