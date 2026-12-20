# Case384

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case383/) · [Next](../Case385/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Producer_Th component shall operate under a bounded input condition for Data_In. The environment shall keep Data_In greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 139.19 | 7,682 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 47.00 | 5,179 | 3.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 116.19 | 8,071 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 132.24 | 7,862 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 291.50 | 39,703 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 136.93 | 44,619 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 115.70 | 6,468 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 117.91 | 8,603 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 159.49 | 9,031 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 119.99 | 6,688 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 116.01 | 6,696 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.76 | 5,742 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 85.68 | 5,351 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 103.73 | 6,210 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 131.50 | 14,252 | — |
