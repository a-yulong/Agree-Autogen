# Case326

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case325/) · [Next](../Case327/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 152.91 | 12,317 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 55.49 | 7,420 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 112.29 | 13,091 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 192.17 | 12,157 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 234.28 | 23,478 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 1 → 0 | 1 | 544.52 | 74,073 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 126.78 | 11,203 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 155.30 | 13,333 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 145.26 | 14,082 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.26 | 8,453 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 142.32 | 9,899 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.70 | 6,585 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 123.71 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 156.79 | 10,553 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 304.53 | 20,667 | — |
