# Case382

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case381/) · [Next](../Case383/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The B component shall operate under a bounded input condition for Beta3. The environment shall keep Beta3 greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 128.14 | 6,999 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 53.78 | 5,203 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 124.62 | 7,317 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 179.74 | 7,342 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 142.91 | 13,477 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.20 | 24,367 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 125.12 | 6,406 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 124.63 | 7,555 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 136.48 | 8,286 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.24 | 6,091 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 92.20 | 6,009 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.44 | 4,964 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 96.80 | 4,804 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.47 | 5,711 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 174.18 | 13,534 | — |
