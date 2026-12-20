# Case129

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case128/) · [Next](../Case130/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Task component shall execute according to the scheduling and timing constraints defined for Task.impl_1. The implementation shall use the Periodic dispatch protocol, execute with a period of 100 ms, complete compute execution within 0 ms .. 3 ms, and run at priority 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 21 → 21 | 5 | 443.74 | 53,267 | 4.050 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 35.07 | 1,626 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 19 → 4 | 5 | 306.65 | 45,987 | 3.650 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 9 → 9 | 5 | 563.07 | 51,328 | 4.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 36.04 | 4,007 | 3.250 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 4 | 0 | 168.06 | 50,816 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 15 → 18 | 5 | 346.54 | 38,780 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 17 → 4 | 5 | 363.12 | 39,836 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 23 → 4 | 5 | 388.95 | 50,162 | — |
| [Without model analysis](no_model.txt) | Failed validation | 17 → 18 | 5 | 394.26 | 40,398 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 15 → 0 | 3 | 270.85 | 28,097 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 24 → 0 | 4 | 307.29 | 35,662 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 19 → 19 | 5 | 313.10 | 40,990 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 19 → 23 | 5 | 308.42 | 30,756 | — |
| [Full AADL context](full_context.txt) | Failed validation | 19 → 23 | 5 | 404.89 | 67,546 | — |
