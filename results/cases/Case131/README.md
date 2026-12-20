# Case131

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case130/) · [Next](../Case132/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Task component shall execute according to the scheduling and timing constraints defined for Task.impl_1. The implementation shall use the Periodic dispatch protocol, execute with a period of 100 ms, complete compute execution within 0 ms .. 3 ms, and run at priority 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 5 | 0 | 124.78 | 7,445 | 4.025 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 46.23 | 1,950 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 19 → 0 | 3 | 277.78 | 30,118 | 4.250 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 9 → 39 | 5 | 517.47 | 56,437 | 4.125 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 5 | 5 | 384.69 | 40,419 | 3.850 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 5 | 0 | 168.57 | 51,830 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 19 → 20 | 5 | 261.34 | 17,786 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 19 → 24 | 5 | 421.53 | 61,331 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 21 → 8 | 5 | 313.25 | 46,419 | — |
| [Without model analysis](no_model.txt) | Failed validation | 11 → 5 | 5 | 330.92 | 40,140 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 19 → 6 | 5 | 377.48 | 42,091 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 34 → 0 | 4 | 365.45 | 44,375 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 19 → 23 | 5 | 302.12 | 35,843 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 19 → 22 | 5 | 291.59 | 30,941 | — |
| [Full AADL context](full_context.txt) | Failed validation | 23 → 9 | 5 | 394.27 | 63,279 | — |
