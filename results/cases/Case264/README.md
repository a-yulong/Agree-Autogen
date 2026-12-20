# Case264

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case263/) · [Next](../Case265/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 170.69 | 14,331 | 4.575 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 7 → 7 | 0 | 71.41 | 7,087 | 4.375 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 173.34 | 24,180 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 208.16 | 14,485 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 317.62 | 11,216 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 241.53 | 17,538 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 150.68 | 13,680 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 151.63 | 15,375 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 155.55 | 15,972 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.35 | 8,321 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 123.49 | 12,480 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 106.46 | 6,954 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 202.47 | 12,400 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 131.23 | 13,346 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 214.65 | 39,230 | — |
