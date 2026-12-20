# Case432

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case431/) · [Next](../Case433/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The DPS component shall bound the dps2 output at every evaluation step. The dps2 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 107.33 | 7,021 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 105.61 | 7,074 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 115.41 | 7,448 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 132.59 | 7,338 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 183.31 | 14,539 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 122.82 | 43,419 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.21 | 5,948 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 111.90 | 8,406 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 122.52 | 9,124 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.38 | 6,534 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 85.47 | 6,178 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.07 | 5,730 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 81.90 | 4,740 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 92.77 | 5,411 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 254.09 | 23,085 | — |
