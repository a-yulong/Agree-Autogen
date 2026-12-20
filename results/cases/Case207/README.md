# Case207

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case206/) · [Next](../Case208/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall assert D1_ecam_info whenever D1_in_flight is true. If D1_in_flight is false, this requirement imposes no additional condition on D1_ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 199.45 | 14,356 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.24 | 7,051 | 3.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 194.28 | 24,723 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 199.36 | 14,470 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 211.12 | 28,040 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 166.17 | 19,426 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 257.87 | 13,481 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 184.29 | 15,413 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 241.51 | 15,819 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.87 | 7,963 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 122.13 | 11,740 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.47 | 6,438 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 128.32 | 12,202 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 127.64 | 13,091 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 336.17 | 22,477 | — |
