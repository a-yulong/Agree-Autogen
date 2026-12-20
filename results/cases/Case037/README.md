# Case037

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case036/) · [Next](../Case038/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Speed_Control component shall implement PID control logic using proportional gain P = 1.0, derivative gain D = 0.0, and integral gain I = 0.0. The component shall compute the error e as the difference between the target speed input and the actual speed input. It shall calculate the error integration term e_int as the integral of e over time and the error derivative term e_dot as the derivative of e with respect to time. The Speed_Control implementation shall ensure that the Actuator_Input output is strictly equal to the control law result P * e + D * e_dot + I * e_int.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 13 → 22 | 5 | 451.60 | 56,510 | 4.225 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 8 → 8 | 0 | 50.73 | 1,862 | 4.300 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 5 → 14 | 5 | 319.20 | 48,224 | 3.925 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 28 → 11 | 5 | 481.44 | 66,041 | 2.600 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 5 | 351.83 | 50,356 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 11 | 0 | 279.48 | 28,992 | 2.875 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 9 → 15 | 5 | 326.66 | 39,541 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 5 → 16 | 5 | 392.72 | 56,781 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 22 → 7 | 5 | 379.33 | 56,318 | — |
| [Without model analysis](no_model.txt) | Failed validation | 5 → 16 | 5 | 376.82 | 45,072 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 15 → 11 | 5 | 355.69 | 37,964 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 14 → 0 | 4 | 326.41 | 34,104 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 11 → 17 | 5 | 347.01 | 39,584 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 11 → 22 | 5 | 289.22 | 30,166 | — |
| [Full AADL context](full_context.txt) | Failed validation | 22 → 12 | 5 | 351.59 | 44,760 | — |
