# Case282

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case281/) · [Next](../Case283/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 155.24 | 12,233 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 147.14 | 7,420 | 3.750 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 154.39 | 13,017 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 152.92 | 12,432 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 275.16 | 23,666 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 180.92 | 38,972 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 135.49 | 11,201 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 136.99 | 13,473 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 140.10 | 13,775 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.76 | 8,585 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 144.12 | 9,796 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.95 | 6,591 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 114.47 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 130.14 | 10,412 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 154.35 | 20,621 | — |
