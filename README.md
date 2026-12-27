# PC-7958: Non-Closure of Fewster–Verch Instruments Under Adaptive Causal Composition (PSNI-Preserving Counterexample)

- **Problem**: PC-7958 (*Closure of Fewster–Verch instruments under adaptive causal composition*)
- **Author**: Bo Chen (University of Hong Kong, `bochencs`)
- **AI Assistance**: GPT-6 series (`trace/session_trace.jsonl`, `AI_TRAJECTORY.md`)

## Main Result

We resolve PC-7958 in the negative under the overlap rule for adaptive causal composition of Fewster–Verch (FV) schemes. On the mass-one real Klein–Gordon vacuum net on two-dimensional Minkowski spacetime, we construct an explicit three-node adaptive network of normal FV instruments (`PROOF.md`, `paper.pdf`):
- Only the two early nodes use quantum probes (independent copies of the same free field); the late node uses a smooth classical source with identical connected support in every branch.
- The resulting effective instrument is local and satisfies **past support non-increase (PSNI)** with respect to the union of the three interaction zones (ruling out direct-signalling artifacts).
- Even the summed (unselective) channel of the network lies at a strictly positive quantitative distance from every single-scheme FV channel localized in the union of the interaction zones.

## Verification

```bash
python3 -B scripts/check_geometry.py
shasum -a 256 -c SHA256SUMS
```
