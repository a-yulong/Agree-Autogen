# Case034

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case033/) · [Next](../Case035/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ResponseSelection component shall prioritize aircraft based on geographic longitude when resolving altitude conflicts. Specifically, when a threat is detected and the own aircraft's altitude is equal to the threat's altitude, the component shall select the maneuver command from the maneuver templates based on the longitudinal position: if the own longitude is greater than the threat longitude, the command for climbing (50) shall be selected; otherwise, the command for descending (-50) shall be selected. When the own aircraft's altitude is lower than the threat's altitude, the component shall output the top intrusion avoidance command (-10). When the own aircraft's altitude is higher than the threat's altitude, the component shall output the bottom intrusion avoidance command (10). The component shall receive inputs including threatDetected (Boolean), threatAltitude (Float), ownAltitude (Float), ownLongitude (Int), and threatLongitude (Int), and shall produce the requiredVerticalVelocity (Int) output.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 133.52 | 10,895 | 4.525 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 7 → 7 | 0 | 86.78 | 8,091 | 2.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.45 | 10,778 | 4.025 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 61.80 | 4,566 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 165.43 | 19,319 | 4.600 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 220.19 | 29,377 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 14 → 0 | 2 | 279.14 | 30,325 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 112.96 | 11,432 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 129.39 | 12,956 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 11 → 0 | 2 | 225.59 | 34,217 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 137.21 | 7,037 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.09 | 6,516 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 5 → 0 | 3 | 277.65 | 32,316 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 2 → 2 | 5 | 347.05 | 33,662 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 9 → 0 | 4 | 434.36 | 67,508 | — |
