# Case259

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case258/) · [Next](../Case260/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 206.46 | 9,171 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 139.44 | 7,076 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 5 | 343.78 | 48,573 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 73.80 | 4,818 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 204.85 | 19,069 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 191.41 | 12,554 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 5 → 0 | 2 | 344.86 | 23,053 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 173.54 | 10,551 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 134.54 | 11,144 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.25 | 7,122 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 102.34 | 8,112 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.02 | 6,163 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 108.73 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 105.99 | 7,688 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 171.21 | 21,432 | — |
