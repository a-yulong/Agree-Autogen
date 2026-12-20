# Case071

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case070/) · [Next](../Case072/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall define the implementation-level signal routing for thr_mgmt.i. In the implementation layer, thr_mgmt.i shall route signal flow from gps_pos to pspg.gps_pos through R2 and signal flow from pspg.speed to speed through R3.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 12 → 0 | 5 | 385.42 | 60,109 | 4.050 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 41.67 | 3,325 | 4.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 12 → 0 | 2 | 174.45 | 29,607 | 4.200 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 55.57 | 6,742 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 109.33 | 1,777 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 190.45 | 17,350 | 4.450 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 1 | 181.16 | 15,507 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 2 | 274.66 | 34,424 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 110.21 | 9,415 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 104.07 | 7,361 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 8 → 26 | 5 | 351.82 | 55,712 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.89 | 5,682 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 12 → 0 | 3 | 260.48 | 35,624 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 8 → 12 | 5 | 347.13 | 32,516 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 3 | 295.85 | 45,264 | — |
