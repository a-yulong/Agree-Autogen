# Case242

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case241/) · [Next](../Case243/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 184.08 | 14,322 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.45 | 7,052 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 235.69 | 25,090 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 303.35 | 14,599 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 2 | 5 | 535.49 | 85,193 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 180.87 | 50,008 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 193.95 | 13,238 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 173.87 | 15,838 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 193.48 | 15,814 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 87.19 | 8,158 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 147.88 | 12,051 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.25 | 6,480 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 120.49 | 12,161 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 131.10 | 12,999 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 170.53 | 22,461 | — |
