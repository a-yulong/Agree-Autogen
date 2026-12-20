# Case450

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case449/) · [Next](../Case451/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compteur component shall select Data_AilL_Output according to the current Data_AilL_Input value. When Data_AilL_Input is greater than 0, Data_AilL_Output shall equal 1; otherwise Data_AilL_Output shall equal 0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 220.44 | 16,206 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 55.84 | 14,807 | 4.725 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 3 → 1 | 5 | 361.56 | 51,752 | 3.750 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 265.56 | 16,395 | 4.900 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 55.29 | 5,017 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 303.07 | 58,867 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 177.10 | 14,959 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 177.65 | 18,017 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 176.04 | 19,391 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 148.90 | 13,447 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 152.63 | 15,080 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 177.52 | 12,221 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 173.57 | 12,394 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 135.06 | 11,497 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 156.02 | 17,029 | — |
