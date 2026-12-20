# Case214

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case213/) · [Next](../Case215/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 170.65 | 14,316 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.58 | 7,054 | 2.650 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 146.76 | 15,437 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 310.24 | 14,531 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 182.10 | 12,485 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 173.23 | 27,643 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 200.86 | 13,439 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.57 | 15,387 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 199.07 | 15,786 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.85 | 7,933 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 123.99 | 12,348 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.25 | 6,617 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 123.00 | 12,138 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 185.02 | 13,026 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 293.73 | 22,424 | — |
