# Case261

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case260/) · [Next](../Case262/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall assert ecam_info whenever in_flight is true. If in_flight is false, this requirement imposes no additional condition on ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 146.31 | 9,115 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 162.85 | 7,093 | 4.250 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 180.64 | 17,351 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 171.52 | 9,463 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 170.26 | 18,197 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 199.25 | 12,600 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 144.38 | 7,950 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 136.31 | 10,017 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 139.02 | 10,468 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.63 | 7,198 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 105.56 | 7,907 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.90 | 5,863 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.67 | 6,917 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 109.31 | 7,661 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 196.51 | 21,520 | — |
