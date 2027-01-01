# An Empirical Study of Hybrid Retrieval Gains under Conformal Filtering

arXiv: https://arxiv.org/abs/2612.49484

## Core idea
Compares BM25, dense and RRF hybrid retrieval before and after a split-conformal filter that withholds weakly supported answers.

## Results (verbatim)
> "On a test set of 300 NewsQA questions, replacing dense retrieval with hybrid retrieval elicited 36 more answers from GPT-6 Luna. Yet users of the filtered system would have received 13 fewer answers." (Sec. 1)

> "BM25, however, returned more answers than either alternative and achieved the highest conditional EM after filtering." (Sec. 4.1)

The authors report that the NewsQA reversal is sensitive to the calibration split.

## Score 8/10
- A 2: conformal abstention is a technique outside the current axes.
- B 2: SQuAD, NewsQA, HotpotQA with BM25 and dense baselines.
- C 1: code linked; LICENSING.md grants no public license.
- D 2: MiniLM retrieval and scoring; the study generated with API models.
- E 1: needs a conformal filter and calibration split.

## Axis
New-Techniques. Retriever arms are expressible (`retrieval_strategy`); the conformal filter is not.
