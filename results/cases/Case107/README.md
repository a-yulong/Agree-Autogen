# Case107

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case106/) · [Next](../Case108/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The systemHM_process component shall define the implementation-level signal routing for systemHM_process.impl. In the implementation layer, systemHM_process.impl shall route signal flow from arlarm_acc_in&lt; to alarmAggregator.arlarm_acc_in through C1 and signal flow from arlarm_adirup_in&lt; to alarmAggregator.arlarm_adirup_in through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 133.54 | 9,557 | 3.800 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 75.11 | 16,180 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 113.03 | 10,021 | 4.050 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 67.82 | 5,776 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 80.79 | 6,254 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 232.58 | 29,467 | 4.025 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 107.07 | 8,658 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 2 | 207.30 | 39,741 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 2 | 246.87 | 40,612 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 1 | 158.78 | 21,196 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 115.83 | 8,142 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 16 → 0 | 2 | 203.70 | 28,459 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.19 | 7,253 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 112.15 | 8,162 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 14 → 0 | 1 | 234.43 | 43,143 | — |
