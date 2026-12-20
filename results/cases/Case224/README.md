# Case224

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case223/) · [Next](../Case225/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 138.57 | 8,996 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 62.12 | 7,111 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 154.41 | 17,649 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 70.84 | 4,820 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 2 | 5 | 358.75 | 68,317 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 184.77 | 46,565 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 150.19 | 8,048 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 130.07 | 10,686 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.72 | 10,844 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.78 | 7,140 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 103.87 | 8,090 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.31 | 5,972 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 101.09 | 6,817 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 108.98 | 7,545 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 297.63 | 21,390 | — |
