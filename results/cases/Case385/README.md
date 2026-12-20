# Case385

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case384/) · [Next](../Case386/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The A component shall bound the Alpha3 output at every evaluation step. The Alpha3 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 132.49 | 7,541 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 45.58 | 5,198 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 107.02 | 7,824 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 153.53 | 7,710 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 149.69 | 14,843 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 131.61 | 44,239 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 117.52 | 6,406 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 120.90 | 8,768 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 121.66 | 9,907 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 109.06 | 6,666 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 107.72 | 6,482 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.29 | 5,518 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 88.98 | 5,254 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 89.81 | 6,187 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 181.10 | 14,169 | — |
