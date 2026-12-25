# MANTA: Information-Adaptive Context Compression via Matryoshka Tokens and Tolerance-Conditioned Allocation

https://arxiv.org/abs/2612.32455

## Core idea
MANTA compresses each context chunk into nested Matryoshka tokens. A lightweight allocator, conditioned on a loss tolerance, decides how many tokens each chunk keeps, so dense contexts get more budget than redundant ones.

## Key results
> "MANTA consistently outperforms existing context compression methods across different compression ratios, improving average token-F1 by 9.3% relative in domain and 5.4% out of domain over the strongest compression-matched baseline." (Sec. Abstract)

## Rubric: 8/10
- A 2: new compression technique
- B 2: six in-domain and six out-of-domain MRQA datasets vs compression baselines
- C 2: github.com/SII-ljh/MANTA, Apache-2.0
- D 2: 1B–8B backbones
- E 0: soft tokens must be injected into the generator; not possible via Ollama/OpenAI API

## Affected axis
New-Techniques. Not expressible: no context-compression component (gap `context-compression-selection`).
