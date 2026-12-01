# Proof of Alekseyev's zero-diagonal Zarankiewicz conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We prove Max Alekseyev's conjecture in the 29 January 2022 comment on OEIS A191873 (revision 36): for every n ≥ 3, the maximum number of ones in a rectangle-free binary n × n matrix is unchanged when the diagonal is required to be zero, and is one less than the least number of ones that forces a rectangle. In fact, every rectangle-free binary matrix of order n ≥ 3 with at least 2n ones can be given a zero diagonal by permuting its columns, and the threshold 2n is sharp. The argument extends to m × n matrices with 3 ≤ m ≤ n. All diagonal patterns occur in Knuth's order-eight example, but a single diagonal one is impossible at maximum weight in order three.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24644816](https://doi.org/10.5281/zenodo.24644816)
- Concept DOI: [https://doi.org/10.5281/zenodo.24644815](https://doi.org/10.5281/zenodo.24644815)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [alekseyev-a191873](https://mathesis-omega-research.apps.chrono-ai.fun/papers/alekseyev-a191873?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Proof of Alekseyev's zero-diagonal Zarankiewicz conjecture. Mathesis, version 2. https://doi.org/10.5281/zenodo.24644816

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Proposition (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a743692cbc6eee91a28a4b9bbc588b1b69e257e/D5/S3/Combinatorics/Graph/Incidence/AlekseyevA191873ZeroDiagonal.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a743692cbc6eee91a28a4b9bbc588b1b69e257e/D5/S3/Combinatorics/Graph/Incidence/AlekseyevA191873ZeroDiagonal.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a743692cbc6eee91a28a4b9bbc588b1b69e257e/D5/S3/Combinatorics/Graph/Incidence/AlekseyevA191873ZeroDiagonal.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5a743692cbc6eee91a28a4b9bbc588b1b69e257e/D5/S3/Combinatorics/Graph/Incidence/AlekseyevA191873ZeroDiagonal.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
