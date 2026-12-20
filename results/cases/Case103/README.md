# Case103

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case102/) · [Next](../Case104/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_process component shall define the implementation-level signal routing for acc_process.impl. In the implementation layer, acc_process.impl shall route control signal from acc1_event_in to acc1.acc1_command_in through C1 and control signal from acc2_event_in to acc2.acc2_command_in through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 208.35 | 25,070 | 3.200 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 72.45 | 16,164 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 117.65 | 10,899 | 3.875 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 102.20 | 6,385 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 236.00 | 21,023 | 3.275 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 236.71 | 29,681 | 3.475 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 114.52 | 9,817 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 110.95 | 12,150 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 4 → 16 | 5 | 388.55 | 74,115 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 105.05 | 7,341 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 6 → 30 | 5 | 379.33 | 67,914 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 14 → 0 | 1 | 149.61 | 16,456 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 4 → 6 | 5 | 430.58 | 44,258 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 122.48 | 9,220 | — |
| [Full AADL context](full_context.txt) | Failed validation | 48 → 2 | 5 | 627.03 | 122,266 | — |
