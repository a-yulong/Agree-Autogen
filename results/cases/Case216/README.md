# Case216

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case215/) · [Next](../Case217/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a Boolean input condition on D1_engine_running. The environment shall provide D1_engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 245.30 | 14,676 | 3.650 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.21 | 7,044 | 4.025 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 153.46 | 15,263 | 4.900 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 291.96 | 14,504 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 155.92 | 12,464 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 171.01 | 49,262 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 144.39 | 13,628 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 189.63 | 15,656 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 169.77 | 16,002 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.32 | 9,170 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 134.17 | 12,452 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 101.63 | 7,037 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 172.59 | 12,353 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 124.48 | 13,091 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 335.24 | 35,634 | — |
