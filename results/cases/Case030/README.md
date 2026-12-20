# Case030

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case029/) · [Next](../Case031/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GeoFence_singleton component shall maintain a real-valued recursive variable t with an initial value of 0.0 and a step size of 0.1. At the implementation level, the component shall invoke the circleLinearization function from the geofence_nodes library, passing t as a parameter, to compute the distanceFromFence variable. The component shall set the value of the output port timeToRecovery to 1.7. Additionally, the component shall enforce the following guarantee: when the simulation time t reaches or exceeds the recovery time, the distanceFromFence at the current time instance must be greater than the distanceFromFence at the previous time instance, ensuring that the system is executing a recovery action that moves the system away from the geofence boundary.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 7 → 0 | 1 | 221.42 | 14,507 | 3.025 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 37.87 | 1,171 | 3.350 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 223.64 | 20,061 | 3.350 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 38.90 | 3,634 | 2.775 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 499.34 | 37,109 | 3.550 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 206.50 | 14,948 | 3.200 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 16 → 1 | 5 | 344.18 | 27,287 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 7 → 0 | 1 | 164.86 | 16,271 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 7 → 0 | 1 | 178.08 | 18,028 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 7 → 0 | 1 | 170.88 | 14,118 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 114.91 | 6,400 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 15 → 0 | 1 | 146.09 | 12,332 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 118.83 | 5,446 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 4 → 0 | 1 | 136.15 | 10,385 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 7 → 0 | 1 | 152.72 | 15,072 | — |
