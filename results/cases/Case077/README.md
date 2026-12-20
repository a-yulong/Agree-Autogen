# Case077

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case076/) · [Next](../Case078/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall define the implementation-level signal routing for doors_process.imp. In the implementation layer, doors_process.imp shall route signal flow from D1_handle_position to door1.handle_position through connD11 and signal flow from D1_closed to door1.closed through connD12.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 190.51 | 32,086 | 4.050 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 76.63 | 9,615 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 315.94 | 90,866 | 3.875 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 217.23 | 15,399 | 4.250 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 3 | 629.55 | 52,132 | 3.775 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 167.78 | 49,877 | 4.475 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 8 | 5 | 402.52 | 88,699 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 8 → 132 | 5 | 592.76 | 166,029 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 8 → 132 | 5 | 568.46 | 125,091 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 2 | 5 | 408.03 | 86,478 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 1 | 231.42 | 29,560 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 8 → 0 | 1 | 159.56 | 23,650 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 4 | 394.31 | 82,504 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 8 → 0 | 1 | 167.57 | 20,178 | — |
| [Full AADL context](full_context.txt) | Failed validation | 8 → 16 | 5 | 498.25 | 132,969 | — |
