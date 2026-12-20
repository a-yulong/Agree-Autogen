# Case104

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case103/) · [Next](../Case105/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_process_emv2 component shall define the implementation-level signal routing for acc_process_emv2.impl. In the implementation layer, acc_process_emv2.impl shall route signal flow from acc1_input to acc1.acc1_input through C21 and signal flow from acc2_input to acc2.acc2_input through C22.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 8 → 6 | 5 | 483.60 | 89,920 | 4.350 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 136.83 | 16,174 | 4.725 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 6 | 5 | 387.03 | 62,115 | 4.475 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 82.83 | 4,914 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 45.13 | 5,254 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 229.77 | 27,195 | 4.425 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.53 | 8,563 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 2 | 266.72 | 33,389 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 8 → 24 | 5 | 680.21 | 102,442 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 6 | 5 | 429.27 | 87,697 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 8 → 24 | 5 | 419.76 | 88,026 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 48 → 0 | 1 | 164.24 | 23,480 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 8 → 24 | 5 | 321.18 | 74,956 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 8 → 24 | 5 | 334.03 | 40,364 | — |
| [Full AADL context](full_context.txt) | Failed validation | 24 → 6 | 5 | 642.84 | 146,410 | — |
