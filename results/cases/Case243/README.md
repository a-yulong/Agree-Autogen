# Case243

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case242/) · [Next](../Case244/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall assert D1_ecam_info whenever D1_in_flight is true. If D1_in_flight is false, this requirement imposes no additional condition on D1_ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 178.19 | 14,438 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 61.15 | 7,051 | 3.050 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 206.60 | 24,725 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 277.55 | 14,483 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 143.53 | 16,372 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 198.70 | 50,318 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 174.48 | 13,370 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 159.71 | 15,459 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 160.53 | 15,778 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.66 | 7,997 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 153.36 | 11,844 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.71 | 6,359 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 161.02 | 12,202 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 194.77 | 12,989 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 192.53 | 23,837 | — |
