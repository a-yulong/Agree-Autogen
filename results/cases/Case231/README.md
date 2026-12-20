# Case231

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case230/) · [Next](../Case232/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall assert D1_ecam_info whenever D1_in_flight is true. If D1_in_flight is false, this requirement imposes no additional condition on D1_ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 159.58 | 14,491 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 64.54 | 7,051 | 3.150 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 261.42 | 24,784 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 317.51 | 14,503 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 846.82 | 26,849 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 201.45 | 50,114 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 140.08 | 13,444 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 144.11 | 15,167 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 173.11 | 15,933 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.25 | 8,148 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 128.19 | 11,834 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.43 | 6,378 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 127.95 | 12,202 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 128.95 | 13,038 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 248.25 | 22,605 | — |
