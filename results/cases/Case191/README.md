# Case191

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case190/) · [Next](../Case192/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D2_dps. The environment shall keep D2_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 193.04 | 14,529 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 18 → 18 | 0 | 193.48 | 7,221 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 128.47 | 15,349 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 243.38 | 14,456 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 319.97 | 26,690 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 169.50 | 48,788 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 182.78 | 13,307 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 201.68 | 14,992 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 268.36 | 15,941 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.81 | 8,132 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.07 | 12,260 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.20 | 6,456 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 115.69 | 12,669 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 125.12 | 12,801 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 268.87 | 21,580 | — |
