# Case417

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case416/) · [Next](../Case418/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 143.46 | 9,058 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 98.57 | 7,111 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 147.81 | 17,761 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 66.15 | 4,794 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 190.27 | 18,288 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.99 | 46,413 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 108.37 | 7,934 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 128.16 | 10,423 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.52 | 10,691 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 86.79 | 6,901 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 112.04 | 7,980 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.05 | 6,001 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.22 | 6,817 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 92.46 | 7,611 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 187.07 | 22,884 | — |
