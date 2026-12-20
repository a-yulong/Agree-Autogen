# Case183

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case182/) · [Next](../Case184/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall assert D1_ecam_info whenever D1_in_flight is true. If D1_in_flight is false, this requirement imposes no additional condition on D1_ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 154.83 | 14,256 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 100.82 | 7,051 | 3.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 208.20 | 24,735 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 256.82 | 14,523 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 416.55 | 26,775 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 177.65 | 49,860 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 234.16 | 13,532 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 202.74 | 15,475 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 178.63 | 15,842 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.28 | 8,120 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 180.85 | 11,798 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 101.83 | 6,385 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 263.36 | 12,204 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 160.06 | 12,987 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 242.33 | 21,779 | — |
