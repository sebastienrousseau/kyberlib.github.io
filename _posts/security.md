---
name: "kyberlib"
short_name: "kyberlib"
title: "Security: threat model and audit status | kyberlib"
description: "How to report a kyberlib vulnerability, its threat model, which functions are constant time, its audit status, supply-chain controls and release checks."
keywords: "kyberlib security, ML-KEM constant time, KyberSlash, kyberlib audit, verify kyberlib release, SLSA"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Security"
headline: "Security model and how to check it"
lead: "What kyberlib defends against, what it leaves to you, and the evidence for each claim, including what has not been done yet."
nav_security: "true"
brand_name: "kyberlib"
brand_id: "kyberlib"
logo_url: "/logo.svg"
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
author_same_as: "[\"https://github.com/sebastienrousseau\"]"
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
copyright_year: "2026"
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
---
## How do I report a vulnerability?

Report it privately through GitHub's
[private vulnerability reporting](https://github.com/sebastienrousseau/kyberlib/security/advisories/new)
(the repository's Security tab, then *Report a vulnerability*), with a
description, the affected version (a commit hash if you have one), a
reproducer and the impact you assessed. Reports are accepted in English or
French. Please do not open a public GitHub issue for a security bug.

The project aims to acknowledge a report within 48 hours, assign a severity
within 7 days, and fix critical issues within 30 days. Disclosure is
coordinated: a fix ships with a patched release, a CVE where one applies, a
RustSec advisory and credit to the reporter if they want it. The full policy,
including safe harbour for good-faith research, is in
[SECURITY.md](https://github.com/sebastienrousseau/kyberlib/security/policy).

Only the latest published 0.0.x release receives security fixes.

## What does kyberlib defend against?

As the caller, you supply a cryptographically secure random-number generator,
manage private keys under your own policy, and move public keys and
ciphertexts over a channel with the integrity you need. Within that, kyberlib
defends against:

| Threat | Defence |
| :--- | :--- |
| Decapsulation oracles | Implicit rejection (FIPS 203, section 6.3): no branch on ciphertext validity |
| Timing leaks in `decapsulate` | Constant-time `verify` and `cmov`; no division on secret values, guarded in CI |
| Secret material left in memory | `ZeroizeOnDrop` on secret keys and shared secrets; secret key types are not `Copy` |
| Panics on malformed input | `try_from` constructors return an error for bad lengths instead of panicking, checked by fuzzing |
| Algorithm confusion | An algorithm identifier and object identifier on each parameter set |

Out of scope: physical attacks such as cold boot, JTAG or fault injection; a
compromised kernel, hypervisor or random-number source; side channels in an
allocator you plug in; and attacks on the operating system's random-number
interface.

## Which functions are constant time?

| Function | Pure-Rust implementation |
| :--- | :--- |
| `decapsulate` | Constant time |
| `encapsulate` | Constant time |
| `verify`, `cmov` | Constant time |
| `poly_compress`, `poly_tomsg` | Constant time, KyberSlash audit clean |
| Key serialisation | Constant time in secret bytes |

With the `fips` feature these operations run in the AWS-LC FIPS module, and
its own constant-time properties apply.

The claim is checked statistically with dudect, a Welch's t-test on timing
distributions; the latest published results are on the
[performance page](/benchmarks/#is-decapsulation-constant-time). The division
audit is recorded in
[ADR 0003](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0003-kyberslash-audit.md)
and enforced by `scripts/kyberslash-guard.sh` in CI.

## Has it been audited?

**Not yet.** Version 1.0 will not be tagged until a third-party audit is
complete and its findings are fixed and re-verified
([issue #177](https://github.com/sebastienrousseau/kyberlib/issues/177)). The
request for proposals, the materials package and the readiness checklist for
auditors are in
[docs/audits](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/audits).

## FIPS 140-3

A pure-Rust crate cannot be FIPS 140-3 validated on its own. Passing the NIST
ACVP vectors shows kyberlib's output matches FIPS 203; it is not a CMVP
certificate. For a workload that must use a validated module, the `fips`
feature runs the typed ML-KEM API inside the AWS-LC FIPS module through
`aws-lc-rs`, keeping kyberlib's API and key encodings. kyberlib itself holds
no certificate and will not be submitted for one
([ADR 0007](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0007-no-cmvp-submission.md)).
Which operations stay outside the module, and how to check certificate
coverage for your environment, is in
[docs/FIPS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/FIPS.md).

## How is the supply chain controlled?

- `cargo deny` runs in CI and checks licences, advisories and sources.
- `cargo vet` records audits imported from other organisations' audit sets.
- A CI job builds the workspace from `cargo vendor` output, offline.
- `Cargo.lock` is committed, and every GitHub Action is pinned to a commit.
- The core library's only required runtime dependencies are `rand_core` and
  `zeroize`.

## Verifying a release

The release workflow records SLSA build provenance for each `.crate` file it
publishes, signed through GitHub's artifact attestations, and attaches the
crate, its provenance bundle, a keyless cosign bundle, SHA-256 and SHA-512
sums, a CycloneDX SBOM for each crate and a CycloneDX cryptography bill of
materials to the release, such as
[v0.0.23](https://github.com/sebastienrousseau/kyberlib/releases/tag/v0.0.23).
To check them:

```bash
gh release download v0.0.23 -R sebastienrousseau/kyberlib \
  --pattern 'kyberlib-0.0.23.crate*' --pattern SHA256SUMS
gh attestation verify --owner sebastienrousseau \
  --bundle kyberlib-0.0.23.crate.intoto.jsonl kyberlib-0.0.23.crate
cosign verify-blob \
  --certificate-identity-regexp '^https://github\.com/sebastienrousseau/kyberlib/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  --bundle kyberlib-0.0.23.crate.sigstore.json kyberlib-0.0.23.crate
shasum -a 256 --ignore-missing -c SHA256SUMS
```

The attestation names `.github/workflows/release.yml` at the `v0.0.23` tag as
the build that produced the file.
