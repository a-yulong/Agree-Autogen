# Case240

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case239/) · [Next](../Case241/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 165.11 | 14,716 | 4.025 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 139.86 | 7,095 | 4.600 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 205.43 | 15,259 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 253.68 | 14,482 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 215.26 | 12,451 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 149.17 | 17,405 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 196.74 | 14,139 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 189.48 | 15,677 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 171.96 | 15,548 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.28 | 8,208 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 189.95 | 12,341 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 104.84 | 6,947 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 150.56 | 12,400 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 241.30 | 13,228 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 2 | 329.67 | 48,807 | — |
