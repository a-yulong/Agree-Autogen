# Case320

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case319/) · [Next](../Case321/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 133.75 | 12,299 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 116.13 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 111.29 | 13,169 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 173.72 | 12,453 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 248.47 | 23,628 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 170.75 | 41,036 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 131.02 | 11,214 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 124.89 | 13,264 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 127.34 | 14,011 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.93 | 8,375 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 154.79 | 9,667 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.46 | 6,772 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 110.14 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 112.83 | 10,547 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 175.07 | 20,628 | — |
