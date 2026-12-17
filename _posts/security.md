---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib security: threat model, constant time, audit status"
description: "How kyberlib handles security: the threat model, constant-time evidence per function, the FIPS 140-3 route, audit status and how to verify a signed release."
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
product_version: "0.0.26"
footer_independence: "kyberlib is an independent open-source project maintained in a personal capacity. It is not affiliated with or endorsed by any employer."
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-security-0.0.26.png"
breadcrumb_name: "Security"
photo: "https://cloudcdn.pro/kyberlib/v1/images/chip-chosen-soul"
photo_alt: "A glass processor glowing blue on a dark grid of circuitry, rendered in 3D"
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

Each claim is labelled with its evidence, as in the repository's
[SECURITY.md](https://github.com/sebastienrousseau/kyberlib/security/policy).
*Measured* means a recorded statistical run found no leak; *reviewed* means
source or assembly review, enforced by a CI check where one is named. Neither
is a proof.

| Claim | Evidence | Label |
| :--- | :--- | :--- |
| `decapsulate`: implicit rejection, in the secret key and the ciphertext | The 0.0.26 dudect run (at least 200,000 samples per class, largest \|t\| 2.59 against a 4.5 gate, on a pinned laptop core, not an isolated host) and the CT assembly check | Measured |
| `encapsulate`, in the public key | The KyberSlash source review ([ADR 0003](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0003-kyberslash-audit.md)) and `scripts/kyberslash-guard.sh` in CI | Reviewed |
| `verify`, `cmov`, `poly_frommsg`: no secret-dependent branches | A CI branch count in their x86-64 and AArch64 release assembly, and a Valgrind memcheck job over key generation, encapsulation and decapsulation at opt-levels 0, 1, 2, 3, s and z | Reviewed |
| Equality on every secret type | `ct_eq` through `verify`; CI fails if a secret type derives or hand-writes `PartialEq` | Reviewed |
| `poly_compress`, `poly_tomsg`, key serialisation | The KyberSlash source review (ADR 0003) | Reviewed |

With the `fips` feature these operations run in the AWS-LC FIPS module, and
its own constant-time properties apply.

**Versions before 0.0.19 are affected by a timing issue.** In 0.0.18 and
earlier, the compiler could turn the masks in `poly_frommsg`, `cmov` and
`verify` into secret-dependent branches or memory accesses at some
optimisation levels. 0.0.19 fixed it with value barriers, and the assembly
and Valgrind checks above keep it fixed. Run 0.0.19 or later; only the latest
release, 0.0.26, receives security fixes.

The dudect method and the per-release results are on the
[benchmarks page](/benchmarks/#is-decapsulation-constant-time).

## Has it been audited?

**Not yet.** Version 1.0 will not be tagged until a third-party audit is
complete and its findings are fixed and re-verified
([issue #280](https://github.com/sebastienrousseau/kyberlib/issues/280)). No
audit has been commissioned yet. The request for proposals, the materials
package and the capability and evidence matrix for auditors are in
[docs/audits](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/audits).
The `kyberlib-hybrid` and `kyberlib-pkcs8` crates stay unpublished until the
audit closes.

## FIPS 140-3

A pure-Rust crate cannot be FIPS 140-3 validated on its own. Passing the NIST
ACVP vectors shows kyberlib's output matches FIPS 203; it is not a CMVP
certificate. For a workload that must use a validated module, the `fips`
feature runs the typed ML-KEM API inside the AWS-LC FIPS module through
`aws-lc-rs`, keeping kyberlib's API and key encodings. Key generation,
encapsulation and decapsulation through the typed API run in the module; seeded
key generation, the legacy byte-array functions, `hazmat` and the key
exchanges stay in pure Rust. The ordinary `decapsulate` falls back to pure Rust
if the module returns an error; `try_decapsulate`, new in 0.0.25, never does.
kyberlib itself holds no certificate and will not be submitted for one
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
sums, CycloneDX SBOMs for the three published crates (`kyberlib`,
`kyberlib-simd` and `kyberlib-wasm`) and a CycloneDX 1.6 cryptography bill of materials to each
[GitHub release](https://github.com/sebastienrousseau/kyberlib/releases).
To check the 0.0.26 release:

```bash
gh release download v0.0.26 -R sebastienrousseau/kyberlib \
  --pattern 'kyberlib-0.0.26.crate*' --pattern SHA256SUMS
gh attestation verify --owner sebastienrousseau \
  --bundle kyberlib-0.0.26.crate.intoto.jsonl kyberlib-0.0.26.crate
cosign verify-blob \
  --certificate-identity-regexp '^https://github\.com/sebastienrousseau/kyberlib/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  --bundle kyberlib-0.0.26.crate.sigstore.json kyberlib-0.0.26.crate
shasum -a 256 --ignore-missing -c SHA256SUMS
```

The attestation names `.github/workflows/release.yml` at the `v0.0.26` tag as
the build that produced the file.
