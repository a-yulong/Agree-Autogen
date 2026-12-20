# Case230

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case229/) · [Next](../Case231/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 207.39 | 14,375 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 63.77 | 7,052 | 3.975 |
| Codestral-2508 · Full | Stage error | — | — | 102.99 | 14,263 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 351.33 | 14,427 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 178.19 | 11,412 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 193.02 | 50,559 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 159.62 | 13,347 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 142.28 | 15,836 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 161.31 | 16,185 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.83 | 8,027 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 130.38 | 11,866 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.84 | 6,432 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 128.59 | 12,157 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 131.95 | 12,933 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 235.46 | 22,392 | — |
