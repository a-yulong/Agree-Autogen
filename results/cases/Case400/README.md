# Case400

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case399/) · [Next](../Case401/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Producer_Th component shall operate under a bounded input condition for Data_In. The environment shall keep Data_In greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 130.64 | 7,594 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 47.15 | 5,179 | 3.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 127.63 | 8,005 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 155.59 | 7,921 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 294.32 | 39,775 | 4.950 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 160.71 | 11,924 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 100.42 | 6,553 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 104.78 | 8,718 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 104.04 | 9,062 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.11 | 6,714 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 113.62 | 6,785 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.48 | 5,881 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 105.84 | 5,351 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 90.79 | 6,276 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 162.39 | 14,475 | — |
