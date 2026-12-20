# Case237

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case236/) · [Next](../Case238/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall assert ecam_info whenever in_flight is true. If in_flight is false, this requirement imposes no additional condition on ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 147.47 | 9,124 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 15 → 15 | 0 | 164.86 | 7,097 | 4.400 |
| Codestral-2508 · Full | Stage error | — | — | 54.02 | 0 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 184.65 | 9,433 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 46.52 | 5,309 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 163.18 | 13,091 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 152.28 | 8,203 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 161.88 | 9,904 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 150.60 | 10,481 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.02 | 7,058 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 108.22 | 7,825 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.35 | 5,901 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.14 | 6,917 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 113.97 | 7,688 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 259.55 | 21,531 | — |
