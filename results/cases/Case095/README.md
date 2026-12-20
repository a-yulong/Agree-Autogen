# Case095

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case094/) · [Next](../Case096/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_hm_process component shall define the implementation-level signal routing for acc_hm_process.impl. In the implementation layer, acc_hm_process.impl shall route data flow from acc_HM.acc1_validated_dataout to v_acc1_dataout through C1 and data flow from acc_HM.acc2_validated_dataout to v_acc2_dataout through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 10 → 20 | 5 | 319.36 | 90,308 | 4.325 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 138.62 | 18,663 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 2 → 2 | 5 | 550.06 | 112,787 | 4.900 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 2 → 2 | 5 | 1049.63 | 104,243 | 3.550 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 3 → 2 | 5 | 2060.10 | 114,265 | 3.750 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 4 | 5 | 1184.10 | 174,997 | 3.625 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 2 → 2 | 5 | 617.89 | 98,070 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 2 → 2 | 5 | 304.46 | 88,471 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 2 → 2 | 5 | 354.21 | 88,180 | — |
| [Without model analysis](no_model.txt) | Failed validation | 2 → 2 | 5 | 261.03 | 78,807 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 2 → 2 | 5 | 244.45 | 80,135 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 2 → 2 | 5 | 260.25 | 75,605 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 2 → 2 | 5 | 198.03 | 73,862 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 2 → 2 | 5 | 435.14 | 35,981 | — |
| [Full AADL context](full_context.txt) | Failed validation | 10 → 4 | 5 | 569.21 | 138,553 | — |
