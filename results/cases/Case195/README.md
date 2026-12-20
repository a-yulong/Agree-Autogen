# Case195

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case194/) · [Next](../Case196/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall assert D1_ecam_info whenever D1_in_flight is true. If D1_in_flight is false, this requirement imposes no additional condition on D1_ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 160.10 | 14,452 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 108.93 | 7,072 | 4.825 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 173.79 | 28,286 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 262.85 | 14,456 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 229.58 | 28,076 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 180.99 | 49,948 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 211.67 | 13,490 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 172.57 | 15,280 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 218.93 | 15,245 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.22 | 8,173 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 131.53 | 11,804 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.44 | 6,324 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 124.49 | 12,202 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 119.18 | 13,566 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 286.32 | 22,535 | — |
