# Case245

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case244/) · [Next](../Case246/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 154.99 | 9,079 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 23 → 23 | 0 | 63.51 | 7,085 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 130.66 | 9,774 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 205.33 | 9,323 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 58.95 | 5,321 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.05 | 45,214 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 154.25 | 8,039 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.47 | 10,318 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.25 | 10,684 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.13 | 7,073 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 124.88 | 8,049 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 84.48 | 6,180 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 101.73 | 6,864 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 106.76 | 7,637 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 239.30 | 21,804 | — |
