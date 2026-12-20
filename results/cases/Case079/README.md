# Case079

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case078/) · [Next](../Case080/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall define the implementation-level signal routing for doors_process.imp. In the implementation layer, doors_process.imp shall route signal flow from D1_handle_position to door1.handle_position through connD11 and signal flow from D1_closed to door1.closed through connD12.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 210.41 | 27,059 | 4.650 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 190.54 | 9,615 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 319.87 | 79,758 | 3.825 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 194.58 | 14,843 | 3.675 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 148.97 | 15,375 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 254.08 | 30,874 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 16 → 16 | 5 | 454.91 | 98,039 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 5 | 446.36 | 94,506 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 16 → 4 | 5 | 505.02 | 97,315 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 8 | 5 | 337.62 | 85,914 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 148.47 | 12,023 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 8 → 8 | 5 | 362.69 | 81,349 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 8 → 8 | 5 | 369.55 | 78,406 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 8 → 0 | 2 | 233.97 | 24,578 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 1 | 209.10 | 45,265 | — |
