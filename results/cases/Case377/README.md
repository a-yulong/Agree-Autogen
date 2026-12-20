# Case377

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case376/) · [Next](../Case378/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 253.17 | 12,646 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 56.98 | 7,471 | 4.450 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 351.41 | 57,096 | 4.250 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 157.86 | 12,884 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 437.09 | 61,089 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 188.70 | 47,939 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 161.36 | 11,627 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 144.82 | 13,902 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 145.34 | 14,986 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.92 | 8,472 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 150.79 | 10,118 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.12 | 6,689 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 136.25 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 118.37 | 10,922 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 208.81 | 20,386 | — |
