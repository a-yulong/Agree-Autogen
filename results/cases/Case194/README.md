# Case194

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case193/) · [Next](../Case195/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 147.04 | 14,352 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 162.96 | 7,048 | 3.875 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 166.56 | 25,036 | 4.275 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 288.98 | 14,420 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 179.89 | 12,648 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 174.28 | 49,670 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 160.95 | 13,239 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 234.75 | 15,650 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 180.86 | 15,887 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.62 | 8,070 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 127.76 | 11,898 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 108.06 | 6,303 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 155.96 | 12,238 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 143.25 | 12,908 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 191.65 | 23,910 | — |
