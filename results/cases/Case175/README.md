# Case175

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case174/) · [Next](../Case176/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 184.38 | 9,054 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 61.58 | 7,116 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 226.89 | 26,422 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 172.55 | 9,274 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 187.18 | 19,089 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.15 | 45,808 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 133.09 | 8,037 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 165.32 | 10,376 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 98.99 | 11,123 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.43 | 7,106 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 109.14 | 8,033 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.09 | 6,160 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 132.02 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 176.23 | 7,709 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 193.15 | 23,135 | — |
