# Case080

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case079/) · [Next](../Case081/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Task component shall execute according to the scheduling and timing constraints defined for Task.impl_1. The implementation shall use the Background dispatch protocol.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 9 → 0 | 3 | 234.32 | 25,671 | 3.250 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 42.69 | 573 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 6 → 0 | 1 | 123.72 | 12,672 | 4.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 130.68 | 6,840 | 3.250 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 459.20 | 28,365 | 3.525 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 152.05 | 49,762 | 4.625 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 6 → 0 | 4 | 350.81 | 23,938 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 114.18 | 7,240 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 106.47 | 7,796 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 114.02 | 5,969 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 10 → 0 | 5 | 439.02 | 35,228 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 12 → 0 | 2 | 205.03 | 16,550 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 87.74 | 4,165 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 96.00 | 5,185 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 7 → 0 | 2 | 188.13 | 17,918 | — |
