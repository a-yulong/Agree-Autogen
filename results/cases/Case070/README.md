# Case070

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case069/) · [Next](../Case071/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Telecommand_Processing component shall execute according to the scheduling and timing constraints defined for Telecommand_Processing.impl. The implementation shall use the Aperiodic dispatch protocol and complete compute execution within 0 ms .. 100 us.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 19 → 0 | 2 | 220.33 | 31,292 | 4.575 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 77.04 | 4,594 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 301.53 | 64,406 | 4.050 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 4 → 0 | 2 | 283.21 | 27,086 | 3.700 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 262.04 | 28,032 | 4.300 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 186.70 | 55,839 | 4.800 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 24 → 0 | 3 | 363.95 | 53,567 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 2 | 193.23 | 27,829 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 4 → 5 | 5 | 405.20 | 58,715 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 6 → 0 | 3 | 258.72 | 33,198 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 2 → 30 | 5 | 505.77 | 95,801 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 3 → 3 | 5 | 423.65 | 55,201 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 8 → 4 | 5 | 343.64 | 44,347 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 129.53 | 13,104 | — |
| [Full AADL context](full_context.txt) | Failed validation | 7 → 1 | 5 | 387.43 | 68,346 | — |
