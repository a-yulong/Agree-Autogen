# Case185

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case184/) · [Next](../Case186/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 132.79 | 9,116 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 18 → 18 | 0 | 111.48 | 7,078 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 117.72 | 9,605 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 184.32 | 9,324 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 189.00 | 18,288 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 169.56 | 45,532 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 144.55 | 8,076 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 95.51 | 10,416 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 171.64 | 10,751 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.62 | 7,281 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.15 | 8,069 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.50 | 5,941 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 115.65 | 6,864 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 112.47 | 7,657 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 297.76 | 21,044 | — |
