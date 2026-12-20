# Case402

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case401/) · [Next](../Case403/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The B component shall operate under a bounded input condition for Beta3. The environment shall keep Beta3 greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 134.34 | 7,130 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 46.20 | 5,200 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 106.42 | 7,496 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 154.20 | 7,348 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 149.73 | 13,437 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.92 | 44,550 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 104.48 | 6,019 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 102.87 | 7,975 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.66 | 8,533 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.30 | 6,228 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 105.03 | 5,925 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.68 | 5,094 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 90.39 | 4,806 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.35 | 5,954 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 136.74 | 14,857 | — |
