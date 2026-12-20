# Case119

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case118/) · [Next](../Case120/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The mitigationActor_th component shall define the implementation-level signal routing for mitigationActor_th.impl. In the implementation layer, mitigationActor_th.impl shall route data flow from mitigation_in to mitigationActor.inData_para through C1 and control signal from mitigationActor.outData_para to mitigation_command through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 191.04 | 17,524 | 4.375 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 88.65 | 12,709 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 116.96 | 9,041 | 3.600 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 10 → 0 | 1 | 244.94 | 18,232 | 4.150 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 38.14 | 4,645 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.38 | 45,465 | 3.475 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 110.00 | 7,727 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 2 | 209.38 | 21,058 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 1 | 188.75 | 19,845 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 1 | 153.83 | 17,231 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 1 | 154.43 | 16,207 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 52 → 15 | 5 | 431.63 | 85,352 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 1 | 144.15 | 13,197 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 8 → 8 | 5 | 282.72 | 30,973 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 15 → 0 | 2 | 344.78 | 69,991 | — |
