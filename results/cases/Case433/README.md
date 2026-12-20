# Case433

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case432/) · [Next](../Case434/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ECAM component shall operate under a Boolean input condition on info_door1. The environment shall provide info_door1 as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 116.40 | 7,212 | 4.400 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 36 → 36 | 0 | 94.57 | 6,840 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 96.08 | 7,281 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 140.22 | 7,223 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 170.02 | 12,811 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 148.95 | 44,625 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 107.03 | 6,261 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 101.15 | 8,141 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 113.08 | 8,717 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 135.90 | 13,836 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 95.40 | 6,305 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.66 | 5,787 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 83.31 | 4,973 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.14 | 5,511 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 131.50 | 20,608 | — |
