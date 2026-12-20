# Case106

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case105/) · [Next](../Case107/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRUp_process component shall define the implementation-level signal routing for ADIRUp_process.impl. In the implementation layer, ADIRUp_process.impl shall route data flow from acc1_input to HM_th.accData_in1 through C1 and data flow from acc2_input to HM_th.accData_in2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 159.95 | 10,554 | 3.175 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 229.24 | 16,170 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 6 | 5 | 353.48 | 75,856 | 3.950 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 8 → 6 | 5 | 469.78 | 61,489 | 4.425 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 205.34 | 20,595 | 4.225 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 250.97 | 36,562 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 117.04 | 10,147 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 108.96 | 11,214 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 130.51 | 11,788 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 105.51 | 7,382 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 116.86 | 8,506 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.62 | 5,801 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 1 | 147.70 | 20,278 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 125.63 | 9,042 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 1 | 222.72 | 40,938 | — |
