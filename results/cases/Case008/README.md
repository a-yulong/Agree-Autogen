# Case008

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case007/) · [Next](../Case009/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The environmental hypothesis for the TCAS_singleton component requires that the nearestIntruderAltitude parameter remains constant during the simulation, and that the following conditions hold: the nearestIntruderAltitude, ownAltitude_in, and nearestIntruderGroundDistance are all greater than 0; the ownHeading is between 0 and 360 degrees; the ownLatitude is between 0 and 90 degrees; and the ownLongitude is between -180 and +180 degrees.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 132.83 | 9,397 | 4.350 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 53.34 | 3,715 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 2 → 2 | 5 | 350.58 | 52,469 | 4.300 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 169.76 | 9,447 | 4.300 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 182.72 | 18,887 | 4.450 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 162.08 | 46,171 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 103.21 | 8,266 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 101.30 | 10,607 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 144.50 | 11,041 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 117.22 | 8,581 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 136.38 | 7,309 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 105.99 | 6,198 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 109.47 | 6,737 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 114.51 | 8,136 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 20 → 0 | 1 | 215.61 | 22,398 | — |
