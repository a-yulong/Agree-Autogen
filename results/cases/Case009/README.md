# Case009

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case008/) · [Next](../Case010/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The environmental hypothesis specification for the TCAS_singleton component requires that the nearestIntruderAltitude parameter remains constant throughout the simulation. It further assumes that the following variables are greater than zero: nearestIntruderAltitude, ownAltitude_in, and nearestIntruderGroundDistance. Additionally, the geographical coordinate ranges for the own ship are constrained as follows: ownHeading must be between 0 and 360 degrees, ownLatitude must be between 0 and 90 degrees, and ownLongitude must be between -180 and +180 degrees.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 128.28 | 9,678 | 4.350 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 44.32 | 3,655 | 3.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 2 | 212.56 | 27,074 | 4.450 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 66.14 | 4,531 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 167.67 | 18,808 | 4.450 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 138.53 | 45,758 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.19 | 8,488 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 103.03 | 10,611 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 123.83 | 11,322 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 133.41 | 8,593 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 168.32 | 7,145 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 183.41 | 6,259 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 119.62 | 6,896 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 121.82 | 8,263 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 133.24 | 13,740 | — |
