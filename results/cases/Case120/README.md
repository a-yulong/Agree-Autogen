# Case120

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case119/) · [Next](../Case121/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The SBC_32F411EDISCOVERY component shall use the deployment bindings defined for SBC_32F411EDISCOVERY.RTOS. The deployment mapping shall bind Software to processor cpu.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 10 → 8 | 5 | 437.33 | 56,027 | 4.150 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 55.62 | 12,129 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 12 → 12 | 5 | 384.52 | 67,573 | 4.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 99.83 | 4,817 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 44.10 | 5,277 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 5 → 5 | 5 | 857.48 | 155,477 | 4.500 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 10 → 5 | 5 | 406.02 | 52,609 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 10 → 6 | 5 | 346.45 | 56,130 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 10 → 5 | 5 | 471.96 | 61,117 | — |
| [Without model analysis](no_model.txt) | Failed validation | 10 → 9 | 5 | 450.79 | 48,730 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 11 → 5 | 5 | 393.07 | 56,034 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 10 → 7 | 5 | 365.26 | 43,587 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 10 → 5 | 5 | 304.56 | 44,693 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 11 → 9 | 5 | 316.04 | 32,970 | — |
| [Full AADL context](full_context.txt) | Failed validation | 11 → 9 | 5 | 386.49 | 67,106 | — |
