# Case182

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case181/) · [Next](../Case183/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 229.75 | 14,491 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.03 | 7,052 | 3.750 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 174.89 | 25,034 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 240.69 | 14,372 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 288.60 | 12,689 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 189.62 | 50,187 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 179.49 | 13,267 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 176.38 | 15,817 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 231.42 | 15,929 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 103.33 | 8,043 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 190.16 | 12,007 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.67 | 6,497 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 121.98 | 12,150 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 122.68 | 13,029 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 238.90 | 21,605 | — |
