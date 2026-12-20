# Case094

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case093/) · [Next](../Case095/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_process_emv2 component shall define the implementation-level signal routing for acc_process_emv2.impl. In the implementation layer, acc_process_emv2.impl shall route signal flow from acc1_input to acc1.acc1_input through C21 and signal flow from acc2_input to acc2.acc2_input through C22.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 4 | 362.47 | 72,502 | 4.100 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 94.03 | 18,840 | 4.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 8 → 0 | 1 | 168.61 | 18,144 | 4.375 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 52.56 | 5,054 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 185.13 | 5,657 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 146.37 | 45,991 | 4.425 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 16 → 0 | 1 | 163.02 | 19,411 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 8 → 24 | 5 | 408.10 | 93,671 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 4 | 402.04 | 65,385 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 2 | 231.15 | 30,284 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 16 → 0 | 1 | 198.08 | 23,779 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 16 → 0 | 1 | 167.94 | 21,003 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 16 → 0 | 1 | 167.56 | 21,472 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 8 → 0 | 4 | 284.52 | 29,384 | — |
| [Full AADL context](full_context.txt) | Failed validation | 24 → 6 | 5 | 476.42 | 156,573 | — |
