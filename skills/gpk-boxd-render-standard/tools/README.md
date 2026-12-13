# Box D V1 replay adapter — review candidate

Original [standard](../SKILL.md) remains unchanged (Git blob 308c1a29d9ec7df8e084dceb90f8f90d1724e9b0).

Use existing Pillow only; no automatic installation.

```sh
python boxd_check.py card.webp --width 2000 --height 800 --review review.json
```

Without review, the visual gate is HOLD. Dimensions are job-specific, not a new D gate.
Review JSON requires sha256, spec_blob, preflight, reviewer, renderer, gates (D1–D7).
Identity strings are not authentication. This adapter checks binding and gate completeness, not aesthetic quality.
No automatic canon promotion.

Local replay: 10/10 checks passed, including both supplied wrong-geometry artifacts, missing review, complete synthetic receipt, wrong hash, failed gate, missing gate, self-review identity, no automatic promotion and wrong spec. Synthetic positive fixture tests logic, not art quality. GitHub CI has not been executed. Artwork and user-specific receipts are not included in this public review branch.

Local source SHA-256: 99f0a2dcb4b14f2dae62d0c909052a09d942f472129985f08091987713aab8e4.
Original package SHA-256: 33c9278ff8783a9a162f43419227a385e0b080a40ce2381ed735637b150fcba5.

GPU execution is unnecessary for this CPU-based verification. No renderer integration, deployment or publication of artwork is authorized by a successful check.
