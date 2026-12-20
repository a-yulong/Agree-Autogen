# Case206

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case205/) · [Next](../Case207/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 157.92 | 14,346 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 73.47 | 7,052 | 3.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 213.63 | 24,915 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 291.96 | 14,534 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 155.82 | 11,392 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 163.22 | 19,819 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 231.07 | 13,245 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 245.51 | 15,940 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 153.84 | 15,471 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.43 | 8,138 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 125.20 | 11,831 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.38 | 6,517 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 106.39 | 12,682 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 210.58 | 12,322 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 343.88 | 22,401 | — |
