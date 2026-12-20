# Case309

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case308/) · [Next](../Case310/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 140.34 | 12,260 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 60.78 | 7,422 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 124.09 | 13,256 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 177.08 | 12,453 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 224.38 | 23,629 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 208.40 | 49,311 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 140.28 | 11,139 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 132.69 | 13,294 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 126.81 | 13,769 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.59 | 8,639 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 167.49 | 10,002 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.07 | 6,579 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 121.45 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 121.62 | 10,474 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 289.47 | 21,139 | — |
