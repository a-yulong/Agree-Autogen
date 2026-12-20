# Case235

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case234/) · [Next](../Case236/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 161.59 | 9,227 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 11 → 11 | 0 | 81.91 | 7,104 | 5.000 |
| Codestral-2508 · Full | Stage error | — | — | 81.26 | 3,267 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 184.47 | 9,288 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 3 | 374.20 | 36,222 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 158.44 | 14,728 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 5 → 5 | 5 | 367.74 | 45,723 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 143.79 | 10,327 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 154.34 | 11,203 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.16 | 7,136 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 107.48 | 8,066 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.33 | 6,005 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 114.99 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 117.36 | 7,634 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 177.26 | 21,452 | — |
