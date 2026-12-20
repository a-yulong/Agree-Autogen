# Case428

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case427/) · [Next](../Case429/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_int component shall operate under a Boolean input condition on door1. The environment shall provide door1 as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 112.88 | 7,462 | 3.750 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 7 → 7 | 0 | 127.22 | 7,105 | 4.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 101.18 | 7,749 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 116.65 | 7,483 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 67.57 | 3,688 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 144.67 | 44,206 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 103.12 | 6,544 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 111.59 | 8,605 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 110.15 | 8,901 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.84 | 6,733 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 89.04 | 6,663 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.70 | 5,773 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 86.58 | 5,214 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 91.09 | 6,130 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 130.60 | 20,461 | — |
