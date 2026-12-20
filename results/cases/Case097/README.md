# Case097

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case096/) · [Next](../Case098/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The systemHM_process component shall define the implementation-level signal routing for systemHM_process.impl. In the implementation layer, systemHM_process.impl shall route signal flow from arlarm_acc_in&lt; to alarmAggregator.arlarm_acc_in through C1 and signal flow from arlarm_adirup_in&lt; to alarmAggregator.arlarm_adirup_in through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 2 → 8 | 5 | 364.96 | 74,745 | 4.575 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 146.86 | 18,663 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 3 → 2 | 5 | 464.71 | 93,000 | 4.125 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 58.78 | 5,712 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 3 → 143 | 5 | 1673.30 | 78,615 | 3.575 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 2 | 5 | 1242.45 | 173,426 | 4.125 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 2 → 6 | 5 | 658.63 | 82,412 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 2 → 14 | 5 | 1326.76 | 98,512 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 10 → 6 | 5 | 354.89 | 95,600 | — |
| [Without model analysis](no_model.txt) | Failed validation | 10 → 10 | 5 | 401.31 | 83,826 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 2 → 2 | 5 | 927.69 | 96,615 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 16 → 16 | 5 | 432.33 | 85,531 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 2 → 6 | 5 | 472.44 | 78,685 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 2 → 2 | 5 | 306.29 | 32,726 | — |
| [Full AADL context](full_context.txt) | Failed validation | 16 → 2 | 5 | 529.77 | 136,586 | — |
