# Case132

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case131/) · [Next](../Case133/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The hello component shall use the deployment bindings defined for hello.impl. The deployment mapping shall bind node_a to processor cpu_rm.p0, bind Node_A to memory mem.segment1, bind node_b to processor cpu_rm.p1, and bind Node_b to memory mem.segment2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 18 → 0 | 2 | 256.25 | 25,309 | 4.675 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 44.55 | 1,943 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 17 | 5 | 333.16 | 55,616 | 3.625 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 76.48 | 3,774 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 3 | 227.95 | 31,871 | 3.575 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 5 | 0 | 163.38 | 51,996 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 16 → 0 | 5 | 328.12 | 38,596 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 23 → 19 | 5 | 374.35 | 64,320 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 18 → 23 | 5 | 423.34 | 60,477 | — |
| [Without model analysis](no_model.txt) | Failed validation | 16 → 16 | 5 | 309.50 | 32,420 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 16 → 0 | 4 | 289.10 | 31,017 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 16 → 0 | 4 | 290.69 | 27,715 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 18 → 15 | 5 | 301.02 | 36,837 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 18 → 21 | 5 | 283.32 | 30,360 | — |
| [Full AADL context](full_context.txt) | Failed validation | 21 → 19 | 5 | 396.63 | 60,816 | — |
