# Case257

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case256/) · [Next](../Case258/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 154.80 | 8,998 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 15 → 15 | 0 | 180.22 | 7,196 | 4.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 133.05 | 9,543 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 174.64 | 9,320 | 4.900 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 55.14 | 5,268 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 181.84 | 11,709 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 147.98 | 8,059 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 228.29 | 10,239 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 135.69 | 10,585 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.62 | 7,373 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 109.47 | 8,049 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.21 | 6,072 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 129.82 | 6,866 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 109.69 | 7,614 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 168.21 | 21,788 | — |
