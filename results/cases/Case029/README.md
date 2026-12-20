# Case029

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case028/) · [Next](../Case030/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GeoFence_singleton component shall establish a real-valued recursive variable t with an initial value of 0.0 and a step size of 0.1. At the implementation level, the component shall invoke the circleLinearization function from the geofence_nodes library, passing t as a parameter, to compute the distanceFromFence variable. The component shall set the value of the output port timeToRecovery to 1.7. The component shall guarantee that when the simulation time t reaches or exceeds the recovery time, the distanceFromFence at the current moment is greater than the distanceFromFence at the previous moment, ensuring the system executes a recovery action that moves the system away from the geofence boundary.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 7 → 0 | 1 | 228.72 | 14,434 | 3.025 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 40.28 | 1,078 | 3.225 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 269.15 | 20,077 | 3.200 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 45.83 | 3,419 | 2.775 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 115.65 | 7,025 | 1.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 204.40 | 11,513 | 3.250 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 14 → 0 | 1 | 189.06 | 13,754 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 7 → 0 | 1 | 225.93 | 16,492 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 1 | 202.70 | 19,803 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 7 → 0 | 1 | 164.10 | 14,536 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 15 → 0 | 1 | 136.39 | 13,003 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 8 → 2 | 5 | 498.56 | 33,269 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 7 → 0 | 1 | 128.25 | 10,122 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 14 → 0 | 1 | 147.73 | 11,219 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 7 → 0 | 1 | 153.59 | 14,784 | — |
