# Case443

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case442/) · [Next](../Case444/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compteur component shall operate under a bounded input condition for Data_AilL_Input. The environment shall keep Data_AilL_Input greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 192.75 | 16,077 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 45.01 | 14,856 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 176.00 | 16,863 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 229.63 | 15,865 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 57.51 | 4,715 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 251.31 | 70,982 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 188.04 | 14,354 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 182.55 | 17,905 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 180.28 | 18,666 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 147.08 | 13,080 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 166.15 | 14,887 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 157.58 | 12,001 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 139.56 | 12,101 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 138.53 | 11,325 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 164.19 | 15,829 | — |
