# Case033

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case032/) · [Next](../Case034/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The TrajectoryExtrapolation component shall compute the intruder's vertical velocity as the difference between the current nearestIntruderAltitude and its value at the previous time step. Using this computed vertical velocity, the component shall predict the future intruder altitude by adding the vertical velocity to the current nearestIntruderAltitude. The resulting projected intruder altitude shall be assigned to the projectedIntruderAltitude output port.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 113.11 | 7,488 | 4.300 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 17 → 17 | 0 | 77.39 | 3,565 | 4.400 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 5 → 1 | 5 | 323.09 | 38,652 | 4.400 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 149.16 | 7,921 | 4.475 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 195.78 | 18,990 | 4.625 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 184.90 | 22,300 | 4.350 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 1 | 174.61 | 12,599 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 4 → 0 | 1 | 167.46 | 16,240 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 4 → 0 | 1 | 176.47 | 17,654 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 10 → 0 | 1 | 162.76 | 15,408 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 163.58 | 6,331 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 28 → 0 | 2 | 248.47 | 29,945 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.16 | 5,118 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 3 → 3 | 5 | 314.45 | 23,529 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 15 → 0 | 2 | 308.71 | 37,085 | — |
