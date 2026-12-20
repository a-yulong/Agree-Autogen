# Case123

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case122/) · [Next](../Case124/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The MAGNETO component shall define the implementation-level signal routing for MAGNETO.IMPL. In the implementation layer, MAGNETO.IMPL shall route data flow from magneto_sub.mag_out_data_x to mag_out_data_x through MAG_PC1 and data flow from magneto_sub.mag_out_data_y to mag_out_data_y through MAG_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 3 → 20 | 5 | 441.27 | 76,856 | 4.100 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 80.66 | 7,209 | 4.725 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 11 | 5 | 349.86 | 58,330 | 4.025 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 2 → 7 | 5 | 477.76 | 49,625 | 3.875 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 85.23 | 4,987 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 7 | 5 | 1041.14 | 161,950 | 4.150 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 3 → 11 | 5 | 366.64 | 62,438 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 14 | 5 | 573.43 | 94,023 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 3 → 14 | 5 | 462.05 | 89,468 | — |
| [Without model analysis](no_model.txt) | Failed validation | 7 → 14 | 5 | 661.59 | 66,857 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 6 → 14 | 5 | 460.17 | 67,508 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 3 → 14 | 5 | 452.58 | 78,815 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 4 → 11 | 5 | 351.69 | 61,510 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 5 → 23 | 5 | 302.04 | 44,559 | — |
| [Full AADL context](full_context.txt) | Failed validation | 10 → 17 | 5 | 440.58 | 98,249 | — |
