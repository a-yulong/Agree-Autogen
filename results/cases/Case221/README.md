# Case221

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case220/) · [Next](../Case222/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 136.60 | 9,079 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 17 → 17 | 0 | 69.17 | 7,076 | 4.850 |
| Codestral-2508 · Full | Stage error | — | — | 52.06 | 0 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 185.86 | 9,351 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 210.74 | 18,242 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 161.96 | 46,181 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 124.99 | 8,073 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 144.23 | 10,269 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 132.15 | 10,875 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.75 | 7,132 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 104.12 | 8,047 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.49 | 6,142 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.59 | 6,868 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 99.80 | 7,600 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 343.38 | 21,701 | — |
