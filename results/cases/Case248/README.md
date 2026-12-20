# Case248

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case247/) · [Next](../Case249/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 160.70 | 9,020 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 51.46 | 7,098 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 405.89 | 59,677 | 4.575 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 159.84 | 9,282 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 44.01 | 5,193 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 162.91 | 25,827 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 133.42 | 8,077 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 159.47 | 10,397 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 152.57 | 10,647 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 90.93 | 7,312 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.76 | 7,925 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.35 | 6,032 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 111.79 | 6,845 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 103.79 | 7,688 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 167.29 | 21,377 | — |
