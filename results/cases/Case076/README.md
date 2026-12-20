# Case076

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case075/) · [Next](../Case077/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall define the implementation-level signal routing for doors_process.imp. In the implementation layer, doors_process.imp shall route signal flow from D1_handle_position to door1.handle_position through connD11 and signal flow from D1_closed to door1.closed through connD12.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 5 | 397.75 | 87,804 | 3.825 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 466.71 | 9,615 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 337.13 | 95,300 | 3.975 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 135.11 | 13,063 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 3 | 490.69 | 48,215 | 3.700 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 199.49 | 20,245 | 4.300 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 16 → 16 | 5 | 419.84 | 96,620 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 8 → 8 | 5 | 467.31 | 95,225 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 16 → 0 | 5 | 443.52 | 87,408 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 16 | 5 | 452.62 | 87,391 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 16 → 0 | 1 | 238.33 | 26,595 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 105 → 0 | 5 | 625.61 | 145,250 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 8 → 8 | 5 | 353.24 | 80,190 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 16 → 8 | 5 | 340.96 | 50,397 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 5 | 417.14 | 127,833 | — |
