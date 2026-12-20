# Case068

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case067/) · [Next](../Case069/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Attitude_Control_Function component shall execute according to the scheduling and timing constraints defined for Attitude_Control_Function.impl. The implementation shall use the Periodic dispatch protocol, execute with a period of 500 us, meet a deadline of 500 us, complete compute execution within 0 ms .. 250 us, and run at priority 1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 273.39 | 8,731 | 4.025 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 86.71 | 4,589 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 4 | 253.27 | 41,570 | 4.425 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 55.20 | 4,259 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 447.67 | 49,570 | 4.300 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 248.43 | 17,146 | 4.850 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 112.70 | 8,086 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 119.39 | 9,864 | — |
| Retrieval depth 7/7/7 | Stage error | — | — | 66.54 | 14,804 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 134.42 | 7,890 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 118.33 | 7,094 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 5 → 0 | 4 | 307.50 | 37,210 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 106.71 | 6,139 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 123.06 | 7,342 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 31 → 0 | 2 | 300.35 | 44,016 | — |
