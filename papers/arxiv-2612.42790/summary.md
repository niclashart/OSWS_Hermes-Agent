# SAGE-I: Salience-Aware, Geometry-Free Compression of Multi-Vector Document Indexes

https://arxiv.org/abs/2612.42790

## Core idea
Post-hoc compression of late-interaction page indexes (ColPali family): a small salience head on a frozen backbone plus budgeted selection or fusion of patch vectors.

## Key results
- "With 64 vectors per page, our geometry-free operator SAGE retains 96.6% of the uncompressed nDCG@5, compared with 95% for AGC, while requiring no backbone fine-tuning." (Abstract)
- "This reduces index size from 4575 to 256 KB per page (17.9x) and accelerates query-time scoring by 12.5x" (Abstract)

## Score 7/10
- A 2: new compression option for late-interaction retrieval
- B 2: ViDoRe v2 and JinaVDR, baselines including AGC
- C 0: no code link
- D 2: frozen backbone plus small head
- E 1: needs a multi-vector provider; visual input adds effort

## Affected axis
Retrieval. Not expressible: no multi-vector retrieval and no visual-document pipeline.
