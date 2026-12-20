# Case250

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case249/) · [Next](../Case251/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 154.95 | 14,228 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 154.24 | 7,209 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 143.24 | 15,345 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 262.64 | 14,466 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 307.43 | 11,261 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.41 | 18,686 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 160.48 | 13,352 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 178.90 | 15,708 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 204.86 | 15,755 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 89.89 | 8,011 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 181.48 | 11,961 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.54 | 6,437 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 126.71 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 135.30 | 13,030 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 183.72 | 22,336 | — |
