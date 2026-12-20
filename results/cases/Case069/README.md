# Case069

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case068/) · [Next](../Case070/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Telecommand_Processing component shall execute according to the scheduling and timing constraints defined for Telecommand_Processing.impl. The implementation shall use the Aperiodic dispatch protocol and complete compute execution within 0 ms .. 100 us.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 7 → 1 | 5 | 363.51 | 56,078 | 4.125 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 74.68 | 4,590 | 4.550 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 298.62 | 64,485 | 4.225 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 60.40 | 5,240 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 309.93 | 19,394 | 4.275 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 208.69 | 27,235 | 4.650 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 8 → 0 | 1 | 172.64 | 20,610 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 10 → 0 | 4 | 311.54 | 49,647 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 5 → 0 | 2 | 203.53 | 31,185 | — |
| [Without model analysis](no_model.txt) | Failed validation | 3 → 21 | 5 | 417.12 | 67,102 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 7 → 0 | 1 | 151.50 | 18,119 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 6 → 0 | 4 | 356.03 | 42,789 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 128.47 | 11,374 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 10 → 9 | 5 | 342.73 | 34,539 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 322.95 | 26,585 | — |
