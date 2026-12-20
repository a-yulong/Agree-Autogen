# Case266

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case265/) · [Next](../Case267/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 162.05 | 14,352 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 150.65 | 7,077 | 3.825 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 177.85 | 25,019 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 265.68 | 14,409 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 258.84 | 27,027 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 227.05 | 16,823 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 161.07 | 13,321 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 148.23 | 15,823 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 150.30 | 15,994 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 84.04 | 8,019 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 160.66 | 12,113 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.09 | 6,516 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 127.75 | 12,159 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 126.10 | 12,863 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 184.96 | 22,422 | — |
