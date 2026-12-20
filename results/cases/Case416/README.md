# Case416

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case415/) · [Next](../Case417/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 178.46 | 9,063 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 92.98 | 7,116 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 177.88 | 26,458 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 195.33 | 9,321 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 282.06 | 53,496 | 4.625 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 145.27 | 45,939 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 119.98 | 8,032 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 126.27 | 10,402 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.04 | 10,981 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.41 | 7,121 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 96.02 | 7,938 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.88 | 6,110 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.88 | 6,839 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 96.15 | 7,650 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 183.60 | 23,002 | — |
