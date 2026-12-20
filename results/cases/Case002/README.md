# Case002

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case001/) · [Next](../Case003/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> When the TCAS_singleton component's ownAltitude_in is equal to the nearestIntruderAltitude, if the ownLongitude is greater than the nearestIntruderLongitude, then set the requiredVerticalVelocity to 50; otherwise, set it to -50. When the TCAS_singleton component's ownAltitude_in is less than the nearestIntruderAltitude, set the requiredVerticalVelocity to 10. When the TCAS_singleton component's ownAltitude_in is greater than the nearestIntruderAltitude, set the requiredVerticalVelocity to -10. Define a boolean variable named ownAircraftGoesUpOnTie internally to represent the condition (ownLongitude &gt; nearestIntruderLongitude).

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 138.79 | 9,846 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 45.62 | 3,581 | 4.700 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 174.18 | 19,136 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 193.13 | 9,758 | 4.550 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 420.67 | 55,476 | 4.550 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 204.97 | 46,717 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 3 | 303.63 | 32,116 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 1 → 1 | 5 | 414.86 | 52,656 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 1 → 1 | 5 | 409.72 | 60,470 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 123.18 | 9,269 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.31 | 7,604 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 48 → 0 | 1 | 174.51 | 26,341 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 111.47 | 7,022 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 130.42 | 8,303 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 152.16 | 13,820 | — |
