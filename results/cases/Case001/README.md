# Case001

[Results](../../README.md) · [Case index](../README.md) · [Next](../Case002/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> When the TCAS_singleton component receives an ownAltitude_in value that equals the nearestIntruderAltitude value, if the ownLongitude in data port value is greater than the nearestIntruderLongitude value, then set the requiredVerticalVelocity out data port to 50; otherwise, set it to -50. When the ownAltitude_in value is less than the nearestIntruderAltitude value, set the requiredVerticalVelocity out data port to 10. When the ownAltitude_in value is greater than the nearestIntruderAltitude value, set the requiredVerticalVelocity out data port to -10. Additionally, define a boolean internal variable named ownAircraftGoesUpOnTie to store the result of the comparison between ownLongitude and nearestIntruderLongitude.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 153.18 | 10,379 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 44.52 | 3,617 | 4.500 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 2 | 5 | 363.43 | 59,623 | 3.525 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 259.11 | 19,149 | 3.700 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 178.66 | 19,237 | 4.550 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 158.63 | 46,711 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 1 → 0 | 2 | 297.82 | 24,413 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 195.55 | 11,211 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 193.83 | 12,461 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 103.16 | 8,936 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 164.13 | 14,801 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 3 → 0 | 1 | 147.94 | 13,250 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 158.14 | 7,086 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 166.96 | 8,608 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 169.70 | 13,708 | — |
