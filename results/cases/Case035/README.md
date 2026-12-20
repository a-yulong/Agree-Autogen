# Case035

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case034/) · [Next](../Case036/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Car component shall assume that the input data Target_Speed.val is always non-negative and less than 150.0. The system shall define the const_tar_speed attribute to indicate the logical state of the target speed being constant. As a guarantee, when const_tar_speed is true, the output data Actual_Speed.val shall not exceed Target_Speed.val, and the absolute value of the difference between Actual_Speed.val in consecutive cycles (representing acceleration) must be strictly less than the constant max_accel, which is 40.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 24 → 4 | 5 | 436.90 | 68,227 | 3.025 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 61.39 | 2,966 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 4 → 10 | 5 | 342.52 | 62,652 | 3.625 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 101.20 | 5,293 | 2.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 31.05 | 0 | 2.725 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 3 → 3 | 5 | 889.51 | 97,371 | 2.400 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 16 → 7 | 5 | 396.32 | 47,489 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 15 → 7 | 5 | 431.21 | 68,237 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 21 → 3 | 5 | 591.15 | 69,186 | — |
| [Without model analysis](no_model.txt) | Failed validation | 17 → 3 | 5 | 377.27 | 51,991 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 11 → 3 | 5 | 379.74 | 62,663 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 14 → 6 | 5 | 354.95 | 46,193 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 20 → 3 | 5 | 413.77 | 47,189 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 22 → 10 | 5 | 341.13 | 39,163 | — |
| [Full AADL context](full_context.txt) | Failed validation | 17 → 3 | 5 | 382.34 | 51,836 | — |
