# Case421

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case420/) · [Next](../Case422/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 134.24 | 14,790 | 3.800 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 12 → 12 | 0 | 124.46 | 7,102 | 3.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 118.21 | 15,335 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 238.51 | 14,431 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 120.37 | 11,193 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 198.18 | 50,220 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 134.63 | 13,843 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 204.91 | 15,647 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 195.24 | 16,061 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.09 | 8,402 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 4 → 0 | 1 | 183.51 | 23,500 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.38 | 7,005 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.82 | 12,388 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 121.25 | 13,204 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 352.50 | 35,127 | — |
