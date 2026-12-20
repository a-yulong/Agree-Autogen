# Case296

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case295/) · [Next](../Case297/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 236.86 | 12,386 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 130.60 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 115.05 | 13,173 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 170.32 | 12,442 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 466.79 | 23,548 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 202.36 | 48,967 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 175.57 | 11,196 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 136.35 | 13,368 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 130.24 | 14,011 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.38 | 8,572 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.49 | 9,783 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.40 | 6,700 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 103.31 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 119.45 | 10,546 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 155.45 | 20,908 | — |
