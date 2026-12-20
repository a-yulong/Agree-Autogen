# Case449

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case448/) · [Next](../Case450/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compteur component shall operate under a bounded Data_AilL_Input input envelope. It shall assume Data_AilL_Input remains between 0 and 100, and shall guarantee Data_AilL_Output remains between 0 and 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 197.71 | 16,779 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 61.31 | 14,870 | 3.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 3 → 0 | 1 | 170.24 | 17,167 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 63.77 | 4,422 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 90.02 | 8,190 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 338.19 | 29,088 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 231.22 | 14,947 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 179.54 | 18,431 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 166.01 | 19,559 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 157.69 | 13,694 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 139.78 | 14,975 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 144.85 | 12,037 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 145.12 | 12,530 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 135.63 | 11,741 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 169.97 | 16,730 | — |
