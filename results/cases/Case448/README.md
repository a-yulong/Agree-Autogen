# Case448

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case447/) · [Next](../Case449/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compteur component shall compute Data_AilL_Output from Data_AilL_Input and Data_AilR_Input. At each evaluation step, Data_AilL_Output shall equal the sum of Data_AilL_Input and Data_AilR_Input.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 194.76 | 16,079 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 61.26 | 14,797 | 4.125 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 176.03 | 17,601 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 3 | 276.24 | 20,633 | 4.825 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 179.22 | 17,771 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 411.37 | 27,452 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 176.41 | 14,586 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 173.50 | 17,939 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 187.06 | 19,329 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 163.31 | 13,216 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 149.80 | 14,819 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 145.40 | 11,753 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 137.63 | 12,123 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 133.79 | 11,503 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 157.12 | 16,629 | — |
