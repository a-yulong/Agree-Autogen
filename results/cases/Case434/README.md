# Case434

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case433/) · [Next](../Case435/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The MethaneMonitoring component shall bound the MethaneLevel output at every evaluation step. The MethaneLevel value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 116.34 | 7,236 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.11 | 1,909 | 3.150 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 109.91 | 7,464 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 47.15 | 3,481 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 335.75 | 28,355 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 142.74 | 44,186 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 104.42 | 6,063 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 108.88 | 8,500 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 101.54 | 9,369 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.49 | 6,178 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 97.33 | 6,238 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.56 | 5,466 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 82.90 | 4,983 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 104.87 | 5,843 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 134.59 | 10,711 | — |
