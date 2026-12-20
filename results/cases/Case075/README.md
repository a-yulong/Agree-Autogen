# Case075

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case074/) · [Next](../Case076/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall define the implementation-level signal routing for thr_mgmt.i. In the implementation layer, thr_mgmt.i shall route signal flow from gps_pos to pspg.gps_pos through R2 and signal flow from pspg.speed to speed through R3.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 109.54 | 8,330 | 3.950 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 86.00 | 3,337 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 8 → 0 | 1 | 139.26 | 17,520 | 4.150 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 18 → 18 | 5 | 455.42 | 59,012 | 3.825 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 62.53 | 4,815 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 194.22 | 55,245 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 99.32 | 6,956 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 3 | 303.81 | 45,254 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 8 → 2 | 5 | 407.68 | 63,954 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 24 → 0 | 1 | 150.96 | 18,685 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 2 | 284.67 | 31,483 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.13 | 5,856 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 12 → 0 | 3 | 226.92 | 31,581 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 95.47 | 6,769 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 12 → 0 | 3 | 397.45 | 49,518 | — |
