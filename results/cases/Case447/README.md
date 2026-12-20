# Case447

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case446/) · [Next](../Case448/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compteur component shall preserve the current Data_AilL_Input value on Data_AilL_Output. For each evaluation step, the Data_AilL_Output output shall equal the Data_AilL_Input input.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 183.18 | 16,025 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 65.08 | 14,784 | 4.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 175.68 | 16,925 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 249.81 | 16,302 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 40.50 | 4,802 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 278.72 | 21,086 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 164.33 | 14,498 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 316.20 | 17,691 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 195.38 | 18,965 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 162.80 | 12,979 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 153.27 | 14,918 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 141.38 | 11,809 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 145.80 | 11,993 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 141.36 | 11,226 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 152.89 | 16,309 | — |
