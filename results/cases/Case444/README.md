# Case444

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case443/) · [Next](../Case445/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compteur component shall operate under a bounded input condition for Data_AilR_Input. The environment shall keep Data_AilR_Input greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 186.64 | 16,102 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 49.94 | 14,769 | 4.275 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 174.96 | 16,913 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 258.32 | 17,180 | 4.775 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 216.27 | 17,726 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 291.75 | 72,933 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 171.19 | 14,453 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 178.98 | 17,782 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 194.46 | 18,500 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 152.60 | 13,011 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 171.16 | 14,710 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 147.48 | 11,826 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 138.92 | 12,141 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 158.01 | 11,193 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 167.61 | 16,305 | — |
