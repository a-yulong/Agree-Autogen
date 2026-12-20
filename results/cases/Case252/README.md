# Case252

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case251/) · [Next](../Case253/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 158.01 | 14,696 | 3.750 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 128.26 | 7,076 | 4.300 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 181.30 | 24,372 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 289.32 | 14,505 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 142.97 | 11,198 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.91 | 17,126 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 209.85 | 13,646 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 190.21 | 15,824 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 286.66 | 16,033 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.95 | 8,248 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 169.68 | 12,881 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.06 | 6,580 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 120.85 | 12,061 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 266.53 | 13,144 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 234.70 | 36,156 | — |
