# Case115

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case114/) · [Next](../Case116/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRUp_solve component shall define the implementation-level signal routing for ADIRUp_solve.impl. In the implementation layer, ADIRUp_solve.impl shall route data flow from solver_in1 to ADIRUp_solve.inData_para1 through C1 and data flow from solver_in2 to ADIRUp_solve.inData_para2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 131.08 | 10,150 | 4.200 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 80.01 | 12,720 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 233.36 | 27,078 | 4.650 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 74.28 | 5,192 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 113.47 | 5,661 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 309.29 | 43,000 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 114.93 | 8,701 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 116.91 | 12,322 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 121.96 | 13,448 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 4 | 286.75 | 66,472 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 114.95 | 8,453 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 12 → 0 | 2 | 200.74 | 27,144 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 6 → 0 | 1 | 147.33 | 19,212 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 148.59 | 18,858 | — |
| [Full AADL context](full_context.txt) | Failed validation | 8 → 8 | 5 | 497.49 | 136,386 | — |
