# Case347

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case346/) · [Next](../Case348/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 118.89 | 8,361 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 58.77 | 7,349 | 3.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 144.53 | 15,635 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 69.95 | 4,734 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 358.79 | 17,139 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 195.82 | 45,254 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 1 → 0 | 1 | 160.67 | 14,047 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 121.04 | 9,804 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 115.51 | 10,724 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 102.41 | 7,656 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.14 | 7,415 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.43 | 6,532 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.75 | 6,925 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 101.26 | 6,617 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 174.32 | 20,049 | — |
