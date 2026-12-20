# Case038

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case037/) · [Next](../Case039/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Speed_Control component shall implement PID control logic using proportional gain P = 1.0, derivative gain D = 0.0, and integral gain I = 0.0. The component shall compute the error e as the difference between the target speed input and the actual speed input. It shall calculate the error integration term e_int as the integral of the error e over time and the error derivative term e_dot as the derivative of the error e. The Speed_Control component shall ensure that the Actuator_Input output is strictly equal to the control law result P * e + D * e_dot + I * e_int. The implementation layer shall enforce this relationship between the computed control signal and the PID calculation results.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 13 → 23 | 5 | 357.31 | 53,648 | 3.700 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 43.60 | 1,907 | 3.525 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 5 → 22 | 5 | 312.34 | 52,927 | 3.475 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 8 → 7 | 5 | 437.29 | 37,604 | 2.900 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 53.49 | 7,789 | 2.725 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 11 | 0 | 207.13 | 12,855 | 3.250 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 11 → 9 | 5 | 349.17 | 36,867 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 5 → 14 | 5 | 414.74 | 51,262 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 17 → 12 | 5 | 429.15 | 54,984 | — |
| [Without model analysis](no_model.txt) | Failed validation | 5 → 15 | 5 | 325.18 | 43,566 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 10 → 7 | 5 | 322.22 | 37,734 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 22 → 29 | 5 | 413.49 | 54,640 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 5 → 14 | 5 | 307.76 | 35,384 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 5 → 16 | 5 | 290.56 | 29,351 | — |
| [Full AADL context](full_context.txt) | Failed validation | 11 → 7 | 5 | 331.65 | 42,478 | — |
