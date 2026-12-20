# Case399

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case398/) · [Next](../Case400/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Computation_Th component shall bound the Data_Out output at every evaluation step. The Data_Out value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 116.88 | 7,222 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 12 → 12 | 0 | 80.28 | 5,202 | 4.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 153.53 | 11,977 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 56.78 | 3,408 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 265.24 | 33,981 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 173.37 | 11,997 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 103.15 | 5,948 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 105.32 | 8,452 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 100.72 | 9,338 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.21 | 6,421 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 107.99 | 6,285 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.00 | 5,566 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 84.08 | 4,871 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 105.18 | 5,616 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 140.04 | 14,641 | — |
