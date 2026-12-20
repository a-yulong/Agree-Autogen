# Case031

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case030/) · [Next](../Case032/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The TCAS component shall define the implementation-level data routing and execution constraints for TCAS.impl. In the implementation layer, TCAS.impl shall route signal flow from nearestIntruderAltitude to surveillance.nearestIntruderAltitude_in through nia_from_external and signal flow from nearestIntruderGroundDistance to surveillance.nearestIntruderGroundDistance_in through nigd_from_external. Additionally, TCAS.impl shall use immediate communication timing on connection nia_from_external, use immediate communication timing on connection nigd_from_external, use immediate communication timing on connection nilo_from_external, and use immediate communication timing on connection oa_from_external.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 12 → 0 | 4 | 358.22 | 55,846 | 3.725 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 60.37 | 3,377 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 6 → 0 | 1 | 156.62 | 22,787 | 4.050 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 102.21 | 4,328 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 505.06 | 22,911 | 4.675 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 246.17 | 29,106 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 18 → 0 | 1 | 242.14 | 22,870 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 18 → 0 | 1 | 254.24 | 25,693 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 18 → 0 | 1 | 223.63 | 26,262 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 18 → 0 | 2 | 232.72 | 32,006 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 12 → 0 | 1 | 176.81 | 19,230 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 12 → 0 | 1 | 140.83 | 15,750 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 6 → 0 | 1 | 262.09 | 18,439 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 18 → 6 | 5 | 452.13 | 39,979 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 10 → 0 | 2 | 269.45 | 42,636 | — |
