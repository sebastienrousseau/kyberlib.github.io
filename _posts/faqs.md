---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib FAQ: ML-KEM, FIPS 140-3, audits, no_std and Wasm"
description: "Answers about kyberlib: how it relates to CRYSTALS-Kyber, which ML-KEM parameter set to use, FIPS 140-3, audit status, no_std, WebAssembly and hybrid TLS."
keywords: "kyberlib faq, ML-KEM vs Kyber, kyberlib FIPS 140-3, kyberlib audit, kyberlib wasm"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
photo: "https://cloudcdn.pro/kyberlib/v1/images/fiber-ying"
photo_alt: "Strands of optical fibre glowing blue at their tips against a dark background"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Frequently asked questions"
lead: "Short answers first; each links to the page with the detail where there is one."
nav_faqs: "true"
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
og_image: "https://cloudcdn.pro/kyberlib/v1/images/og-faqs-0.0.25.png"
breadcrumb_name: "FAQ"
---
## What is kyberlib?

kyberlib is a free, open-source Rust library implementing FIPS 203 ML-KEM, the post-quantum key-encapsulation mechanism standardised from CRYSTALS-Kyber, with the ML-KEM-512, ML-KEM-768 and ML-KEM-1024 parameter sets. See the [features](/features/).

## Is kyberlib the same as CRYSTALS-Kyber?

Not byte for byte. Versions up to 0.0.6 implemented CRYSTALS-Kyber Round 3; since 0.0.7 kyberlib implements FIPS 203 ML-KEM, and keys and ciphertexts from the two are not compatible. The [migration guide](/migration/) explains the upgrade.

## Which parameter set should I use?

ML-KEM-768, NIST security category 3, is the usual choice: the legacy functions, kyberlib-wasm and the X25519MLKEM768 hybrid use it. ML-KEM-512 has smaller keys at category 1, and ML-KEM-1024 reaches category 5. All three share one API; their sizes are in the [API guide](/guide/#parameter-sets).

## Is kyberlib FIPS 140-3 validated?

No. A pure-Rust crate cannot be validated on its own. kyberlib passes the NIST ACVP test vectors for FIPS 203, which is not a CMVP certificate. The `fips` feature runs ML-KEM inside the AWS-LC FIPS module for workloads that need a validated module; see [FIPS 140-3](/security/#fips-140-3).

## Has kyberlib been audited?

Not yet, and no audit has been commissioned. Version 1.0 will not be tagged until a third-party audit is complete and its findings are fixed. The audit materials are listed on the [security page](/security/#has-it-been-audited).

## Does it work without the standard library?

Yes. With default features turned off, the core builds for `no_std` targets that provide `alloc`. You pass in your own random-number generator.

## Can I use it from JavaScript?

Yes, through the [kyberlib-wasm](/features/#webassembly) crate, which wraps ML-KEM-768 with wasm-bindgen. It is published on crates.io and built with `wasm-pack`; there is no npm package.

## Does it support hybrid key exchange for TLS?

Yes. The `kyberlib-hybrid` crate in the repository implements X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024 from RFC 10024, checked against rustls, and the X-Wing KEM. It is complete but stays unpublished on crates.io until the third-party audit.

## Is there a command-line tool?

Only as an experimental preview. [kyberlib-cli](https://github.com/sebastienrousseau/kyberlib-cli) runs an ML-KEM-768 round trip, and all three parameter sets in an interactive terminal UI. It is built from source and not published. kyberlib itself is a library.

## When should I use a different library?

When you need an audited library today (none of the pure-Rust ML-KEM crates has a published third-party audit), a FIPS 140-3 certificate you cannot check coverage for yourself, SIMD speed today (`aws-lc-rs` and `libcrux-ml-kem` have AVX2 and NEON paths), or the hybrid and key-file crates from crates.io. The repository's [comparison](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/COMPARISON.md) says which crate fits each case.

## What does it cost, and under which licence?

Nothing. kyberlib is free software under the Apache License 2.0 or the MIT licence, at your option.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is kyberlib?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "kyberlib is a free, open-source Rust library implementing FIPS 203 ML-KEM, the post-quantum key-encapsulation mechanism standardised from CRYSTALS-Kyber, with the ML-KEM-512, ML-KEM-768 and ML-KEM-1024 parameter sets."
      }
    },
    {
      "@type": "Question",
      "name": "Is kyberlib the same as CRYSTALS-Kyber?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not byte for byte. Versions up to 0.0.6 implemented CRYSTALS-Kyber Round 3; since 0.0.7 kyberlib implements FIPS 203 ML-KEM, and keys and ciphertexts from the two are not compatible."
      }
    },
    {
      "@type": "Question",
      "name": "Which parameter set should I use?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "ML-KEM-768, NIST security category 3, is the usual choice: the legacy functions, kyberlib-wasm and the X25519MLKEM768 hybrid use it. ML-KEM-512 has smaller keys at category 1, and ML-KEM-1024 reaches category 5. All three share one API."
      }
    },
    {
      "@type": "Question",
      "name": "Is kyberlib FIPS 140-3 validated?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. A pure-Rust crate cannot be validated on its own. kyberlib passes the NIST ACVP test vectors for FIPS 203, which is not a CMVP certificate. The fips feature runs ML-KEM inside the AWS-LC FIPS module for workloads that need a validated module."
      }
    },
    {
      "@type": "Question",
      "name": "Has kyberlib been audited?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not yet, and no audit has been commissioned. Version 1.0 will not be tagged until a third-party audit is complete and its findings are fixed."
      }
    },
    {
      "@type": "Question",
      "name": "Does it work without the standard library?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. With default features turned off, the core builds for no_std targets that provide alloc. You pass in your own random-number generator."
      }
    },
    {
      "@type": "Question",
      "name": "Can I use it from JavaScript?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, through the kyberlib-wasm crate, which wraps ML-KEM-768 with wasm-bindgen. It is published on crates.io and built with wasm-pack; there is no npm package."
      }
    },
    {
      "@type": "Question",
      "name": "Does it support hybrid key exchange for TLS?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. The kyberlib-hybrid crate in the repository implements X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024 from RFC 10024, checked against rustls, and the X-Wing KEM. It is complete but stays unpublished on crates.io until the third-party audit."
      }
    },
    {
      "@type": "Question",
      "name": "Is there a command-line tool?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Only as an experimental preview. kyberlib-cli runs an ML-KEM-768 round trip, and all three parameter sets in an interactive terminal UI. It is built from source and not published. kyberlib itself is a library."
      }
    },
    {
      "@type": "Question",
      "name": "When should I use a different library?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "When you need an audited library today (none of the pure-Rust ML-KEM crates has a published third-party audit), a FIPS 140-3 certificate you cannot check coverage for yourself, SIMD speed today (aws-lc-rs and libcrux-ml-kem have AVX2 and NEON paths), or the hybrid and key-file crates from crates.io."
      }
    },
    {
      "@type": "Question",
      "name": "What does it cost, and under which licence?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Nothing. kyberlib is free software under the Apache License 2.0 or the MIT licence, at your option."
      }
    }
  ]
}
</script>
