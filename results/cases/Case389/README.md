# Case389

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case388/) · [Next](../Case390/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The A component shall bound the Alpha3 output at every evaluation step. The Alpha3 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 131.41 | 7,472 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 60.53 | 5,198 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 149.14 | 13,673 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 148.02 | 7,772 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 131.08 | 14,750 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 141.25 | 44,247 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 116.99 | 6,479 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 134.73 | 8,912 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 106.17 | 9,996 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.70 | 6,566 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 98.28 | 6,396 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.16 | 5,475 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 88.05 | 5,292 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 87.30 | 6,178 | — |
| [Full AADL context](full_context.txt) | Failed validation | 1 → 4 | 5 | 313.45 | 53,269 | — |
