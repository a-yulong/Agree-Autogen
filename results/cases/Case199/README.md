# Case199

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case198/) · [Next](../Case200/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 151.23 | 9,132 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 61.10 | 7,116 | 4.750 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 181.20 | 17,928 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 196.93 | 9,383 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 243.63 | 53,282 | 4.575 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 155.68 | 14,220 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 143.72 | 8,190 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 156.86 | 10,644 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 165.56 | 10,969 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.99 | 7,110 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 126.29 | 8,180 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.88 | 6,029 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.94 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 109.76 | 7,762 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 194.84 | 22,898 | — |
