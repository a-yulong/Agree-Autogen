# Case198

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case197/) · [Next](../Case199/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 212.18 | 9,489 | 3.650 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 25 → 25 | 0 | 62.29 | 7,072 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 121.79 | 9,631 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 189.21 | 9,312 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 43.84 | 5,277 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 143.81 | 13,083 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 163.99 | 8,087 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 2 | 368.67 | 29,160 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 4 → 0 | 1 | 260.96 | 23,493 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.15 | 7,203 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 130.39 | 8,156 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.72 | 6,010 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 129.40 | 16,430 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 5 → 0 | 1 | 174.23 | 12,646 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 330.50 | 33,942 | — |
