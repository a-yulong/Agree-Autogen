# Case116

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case115/) · [Next](../Case117/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRUp_HM component shall define the implementation-level signal routing for ADIRUp_HM.impl. In the implementation layer, ADIRUp_HM.impl shall route data flow from accData_in1 to ADIRUp_HM.inData_para1 through C1 and data flow from accData_in2 to ADIRUp_HM.inData_para2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 133.56 | 12,991 | 4.175 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 84.78 | 12,779 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 132.29 | 12,560 | 4.300 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 63.23 | 7,112 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 291.13 | 22,873 | 4.450 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 290.74 | 50,419 | 4.775 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 150.48 | 10,940 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 127.80 | 12,900 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 135.69 | 13,407 | — |
| [Without model analysis](no_model.txt) | Failed validation | 6 → 8 | 5 | 327.52 | 89,045 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 143.71 | 10,417 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.54 | 6,707 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 105.77 | 9,682 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 117.33 | 12,291 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 14 → 0 | 1 | 434.78 | 48,032 | — |
