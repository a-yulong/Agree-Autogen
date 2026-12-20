# Case032

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case031/) · [Next](../Case033/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The TrajectoryExtrapolation component shall define a logical variable intruderVerticalVelocity to represent the rate of change in altitude of the intruder, calculated as the difference between the current nearestIntruderAltitude and its value at the previous time step. The component shall predict the future intruder altitude using linear kinematics by assigning the sum of the current nearestIntruderAltitude and intruderVerticalVelocity to the projectedIntruderAltitude output port.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 4 → 0 | 4 | 368.31 | 32,535 | 2.725 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 67.17 | 5,103 | 4.025 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 327.91 | 36,437 | 4.450 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 12 → 0 | 5 | 437.02 | 39,515 | 2.550 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 248.83 | 19,674 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 148.91 | 45,200 | 4.350 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 1 | 5 | 432.78 | 34,170 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 9 → 0 | 4 | 474.47 | 41,532 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 114.25 | 9,773 | — |
| [Without model analysis](no_model.txt) | Failed validation | 1 → 1 | 5 | 336.83 | 43,862 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 132.28 | 6,556 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 10 → 0 | 2 | 229.02 | 24,506 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 4 → 0 | 2 | 202.53 | 13,297 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 111.13 | 6,190 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 183.69 | 22,851 | — |
