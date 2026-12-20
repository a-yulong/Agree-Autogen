# Case073

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case072/) · [Next](../Case074/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall define the implementation-level signal routing for thr_mgmt.i. In the implementation layer, thr_mgmt.i shall route signal flow from gps_pos to pspg.gps_pos through R2 and signal flow from pspg.speed to speed through R3.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 103.56 | 8,303 | 4.100 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 86.71 | 3,337 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 12 → 0 | 1 | 134.46 | 18,019 | 4.325 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 18 → 0 | 4 | 490.42 | 53,940 | 3.350 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 93.43 | 4,812 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 198.11 | 55,643 | 4.850 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 8 | 5 | 340.63 | 50,574 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 137.62 | 8,831 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 8 → 8 | 5 | 334.76 | 63,882 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 24 → 0 | 3 | 283.18 | 41,283 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 119.47 | 7,245 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.71 | 5,832 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 94.95 | 5,986 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 111.16 | 6,766 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 182.81 | 14,414 | — |
