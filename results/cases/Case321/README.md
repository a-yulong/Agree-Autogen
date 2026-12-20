# Case321

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case320/) · [Next](../Case322/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 188.25 | 12,294 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 65.48 | 7,422 | 3.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 130.15 | 13,085 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 206.86 | 12,248 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 850.63 | 61,293 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.09 | 41,044 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 123.10 | 11,250 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 139.40 | 13,523 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 158.35 | 13,831 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.05 | 8,558 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 109.71 | 9,914 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.78 | 6,667 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.81 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 116.16 | 10,751 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 252.03 | 20,653 | — |
