# Case036

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case035/) · [Next](../Case037/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Car component shall assume that the input data port Target_Speed.val is always non-negative and less than 150.0. The system shall define the const_tar_speed attribute to indicate the logical state of the target speed being constant. As a guarantee, when const_tar_speed is true, the output data port Actual_Speed.val shall not exceed the value of Target_Speed.val. Additionally, the absolute value of the change in Actual_Speed.val between adjacent cycles (acceleration) must be strictly less than the constant max_accel, which is 40.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 4 → 4 | 5 | 429.90 | 58,076 | 4.050 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 36.72 | 2,944 | 4.275 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 4 → 10 | 5 | 343.78 | 62,952 | 3.925 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 56.54 | 5,570 | 2.925 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 210.89 | 6,633 | 2.925 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 14 → 14 | 5 | 917.90 | 106,734 | 3.075 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 11 → 3 | 5 | 433.22 | 57,087 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 21 → 10 | 5 | 366.05 | 55,267 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 10 → 10 | 5 | 452.37 | 69,048 | — |
| [Without model analysis](no_model.txt) | Failed validation | 13 → 20 | 5 | 406.24 | 58,246 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 11 → 4 | 5 | 357.58 | 57,677 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 14 → 3 | 5 | 342.02 | 46,207 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 17 → 3 | 5 | 349.04 | 50,935 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 9 → 10 | 5 | 321.41 | 37,133 | — |
| [Full AADL context](full_context.txt) | Failed validation | 13 → 3 | 5 | 382.46 | 50,203 | — |
