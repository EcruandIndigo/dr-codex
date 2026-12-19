---
name: dr-codex-supply-chain-review
description: "Review one software artifact's provenance, dependency inventory, or release integrity evidence."
---

# Supply-Chain Evidence Review

Inspect provided or authorized read-only artifacts. Do not fetch or install dependencies, probe live infrastructure, run untrusted software, access credentials or alter release policy.

1. Pin artifact name, digest, source revision and builder claims. Compare the supplied SBOM or lockfile scope against the artifact. Distinguish direct and transitive packages.
2. Check that provenance names the same subject digest, relevant source and expected builder. Distinguish reading an attestation from cryptographic verification by an established verifier with proper trust material. Do not try to defeat or weaken verification.
3. Preserve evidence for version, advisory and license assumptions when germane, without testing exploitability. Missing component, digest, identity or provenance is an evidence gap, not proof of tampering.
4. Tiny benign fixture: two inert local files differing by one byte are not interchangeable. Match the observed file to its recorded digest; never present a simulated attestation as authoritative.

Return coverage, trust assumptions, candidate-bound gaps and a defensive next step. Public definitions: [SLSA provenance](https://slsa.dev/spec/v1.1/provenance) and [CycloneDX overview](https://cyclonedx.org/specification/overview/).
