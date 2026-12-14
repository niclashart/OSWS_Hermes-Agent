# New axis proposal — DP-RAG: Dual-Database Supply-Chain Poisoning (arxiv-2612.15364)

- Paper: https://arxiv.org/abs/2612.15364
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
A poisoning evaluation harness: parallel clean/poisoned vector stores with
black-box document injection, measured by retrieval rank, semantic divergence,
ASR and Elo ("91.5% mean Attack Success Rate, 100% top-k retrieval penetration",
Abstract). Needs: corpus-mutation config (`corpus_poisoning: <strategy>`) +
security metrics; RAG-NIMBF has no adversarial-corpus axis. Effort: L.
