# Case225

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case224/) · [Next](../Case226/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall assert ecam_info whenever in_flight is true. If in_flight is false, this requirement imposes no additional condition on ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 146.36 | 9,358 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 17 → 17 | 0 | 178.38 | 7,061 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 4 | 333.54 | 40,885 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 206.52 | 9,404 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 170.99 | 18,369 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 155.76 | 45,741 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 142.31 | 8,087 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 129.35 | 10,053 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.51 | 10,682 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 108.70 | 7,144 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 100.69 | 7,924 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 101.09 | 5,973 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.53 | 6,917 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.17 | 7,741 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 190.11 | 21,351 | — |
