# Case192

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case191/) · [Next](../Case193/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 268.82 | 14,826 | 4.025 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.17 | 7,044 | 3.750 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 169.73 | 24,454 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 13 → 0 | 1 | 334.68 | 23,406 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 189.11 | 11,207 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 184.26 | 50,220 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 186.86 | 13,604 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 161.67 | 15,553 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 259.90 | 16,115 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.70 | 8,448 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 134.97 | 12,610 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 100.25 | 6,326 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 122.45 | 12,998 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 152.70 | 13,307 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 351.37 | 37,286 | — |
