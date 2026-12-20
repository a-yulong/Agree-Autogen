# Case180

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case179/) · [Next](../Case181/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 198.67 | 14,702 | 3.975 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 67.45 | 7,078 | 4.125 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 141.55 | 15,281 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 169.22 | 14,306 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 230.67 | 11,215 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 179.58 | 50,184 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 211.78 | 12,957 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 232.57 | 15,679 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 220.01 | 15,432 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.24 | 8,431 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 167.24 | 12,571 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.64 | 7,150 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 155.80 | 12,400 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 134.20 | 12,852 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 230.57 | 35,607 | — |
