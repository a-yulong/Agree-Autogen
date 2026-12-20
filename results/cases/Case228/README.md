# Case228

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case227/) · [Next](../Case229/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 163.55 | 14,553 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 250.92 | 7,044 | 4.025 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 134.81 | 15,281 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 52.07 | 0 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 102.82 | 11,224 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 177.19 | 49,900 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 255.54 | 13,709 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 174.09 | 15,585 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 150.09 | 16,095 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 108.40 | 8,798 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 135.07 | 12,675 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.68 | 7,112 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 125.09 | 12,061 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 136.53 | 13,282 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 338.09 | 35,609 | — |
