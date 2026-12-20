# Case204

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case203/) · [Next](../Case205/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 162.82 | 14,864 | 4.025 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 141.55 | 7,044 | 3.925 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 135.42 | 15,506 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 276.97 | 14,312 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 220.38 | 12,446 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 152.33 | 19,358 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 299.76 | 13,597 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 245.53 | 15,622 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 226.06 | 16,238 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.51 | 8,277 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 174.81 | 12,637 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.05 | 7,007 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 122.41 | 12,342 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 123.99 | 13,368 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 184.38 | 22,669 | — |
