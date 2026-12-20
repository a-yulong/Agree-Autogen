# Case078

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case077/) · [Next](../Case079/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall define the implementation-level signal routing for doors_process.imp. In the implementation layer, doors_process.imp shall route signal flow from D1_handle_position to door1.handle_position through connD11 and signal flow from D1_closed to door1.closed through connD12.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 8 → 8 | 5 | 340.42 | 93,209 | 3.875 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 77.58 | 9,615 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 314.20 | 91,232 | 4.275 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 233.44 | 14,812 | 3.875 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 700.31 | 69,128 | 3.625 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 174.00 | 49,888 | 4.800 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 8 | 5 | 387.43 | 86,866 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 8 → 8 | 5 | 478.95 | 93,574 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 1 | 195.98 | 28,767 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 5 | 328.62 | 85,390 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 1 | 302.27 | 29,502 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 8 → 8 | 5 | 323.87 | 79,576 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 3 | 274.27 | 52,295 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 8 → 0 | 2 | 224.40 | 24,718 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 4 | 350.44 | 106,463 | — |
