# Case219

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case218/) · [Next](../Case220/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall assert D1_ecam_info whenever D1_in_flight is true. If D1_in_flight is false, this requirement imposes no additional condition on D1_ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 255.26 | 14,456 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 58.64 | 7,051 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 270.06 | 24,749 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 298.96 | 14,518 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 246.68 | 16,411 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 182.92 | 49,724 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 201.89 | 13,398 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 280.76 | 15,114 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 200.26 | 15,838 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 84.10 | 8,049 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 162.43 | 11,778 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.04 | 6,469 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 124.69 | 12,202 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 125.41 | 12,956 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 288.96 | 22,454 | — |
