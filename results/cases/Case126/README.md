# Case126

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case125/) · [Next](../Case127/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GYRO_SUB_wrapper component shall define the implementation-level signal routing for GYRO_SUB_wrapper.i. In the implementation layer, GYRO_SUB_wrapper.i shall route data flow from Spg.gyro_out_data_x to Gyro_Out_Data_X through P1 and data flow from Spg.gyro_out_data_Y to Gyro_Out_Data_Y through P2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 3 → 8 | 5 | 424.59 | 46,307 | 4.175 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.18 | 7,209 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 5 | 5 | 389.05 | 62,545 | 4.100 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 3 → 14 | 5 | 823.84 | 71,551 | 3.775 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 5 | 5 | 427.33 | 60,623 | 4.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 3 → 0 | 2 | 477.71 | 85,305 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 3 → 14 | 5 | 352.57 | 42,889 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 3 → 5 | 5 | 411.84 | 51,439 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 9 → 6 | 5 | 380.78 | 56,226 | — |
| [Without model analysis](no_model.txt) | Failed validation | 3 → 8 | 5 | 346.93 | 55,550 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 9 → 8 | 5 | 369.47 | 56,542 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 6 → 8 | 5 | 403.46 | 51,827 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 3 → 14 | 5 | 302.92 | 40,661 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 3 → 14 | 5 | 282.90 | 29,577 | — |
| [Full AADL context](full_context.txt) | Failed validation | 6 → 14 | 5 | 453.88 | 86,130 | — |
