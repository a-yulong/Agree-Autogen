# Case218

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case217/) · [Next](../Case219/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 289.91 | 14,408 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 143.06 | 7,023 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 196.65 | 25,070 | 4.275 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 163.19 | 9,419 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 298.74 | 12,642 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 193.61 | 49,302 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 141.68 | 13,258 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 205.21 | 15,630 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 165.89 | 15,948 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.25 | 8,001 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 137.08 | 11,949 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 86.94 | 6,432 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 126.21 | 12,161 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 125.80 | 12,939 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 169.65 | 22,393 | — |
