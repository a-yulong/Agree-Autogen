# Case125

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case124/) · [Next](../Case126/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GYRO component shall define the implementation-level signal routing for GYRO.IMPL. In the implementation layer, GYRO.IMPL shall route data flow from gyro_sub.gyro_out_data_x to gyro_out_data_x through GYRO_PC1 and data flow from gyro_sub.gyro_out_data_y to gyro_out_data_y through GYRO_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 3 → 20 | 5 | 686.83 | 82,415 | 3.900 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 53.06 | 7,206 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 5 | 5 | 389.87 | 65,866 | 4.425 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 2 → 8 | 5 | 442.85 | 54,452 | 4.100 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 7 | 5 | 341.67 | 62,435 | 4.025 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 3 | 5 | 936.95 | 178,423 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 3 → 6 | 5 | 410.42 | 62,295 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 3 → 11 | 5 | 426.49 | 73,524 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 3 → 8 | 5 | 548.46 | 83,243 | — |
| [Without model analysis](no_model.txt) | Failed validation | 6 → 11 | 5 | 320.39 | 55,283 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 3 → 14 | 5 | 526.19 | 64,475 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 3 → 8 | 5 | 367.06 | 61,508 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 9 → 11 | 5 | 334.86 | 47,568 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 2 → 8 | 5 | 302.72 | 32,321 | — |
| [Full AADL context](full_context.txt) | Failed validation | 4 → 11 | 5 | 516.26 | 89,383 | — |
