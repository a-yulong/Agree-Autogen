# Case278

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case277/) · [Next](../Case279/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The MethaneMonitoring component shall bound the MethaneLevel output at every evaluation step. The MethaneLevel value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 141.19 | 8,455 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 38.81 | 1,909 | 2.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 124.06 | 7,404 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 169.64 | 7,615 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 223.98 | 13,656 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.58 | 44,074 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 111.00 | 6,243 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 113.44 | 8,428 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 107.18 | 9,317 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.71 | 6,208 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 93.86 | 6,235 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 106.55 | 5,414 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 93.17 | 4,969 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.54 | 5,824 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 104.18 | 10,571 | — |
