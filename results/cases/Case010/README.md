# Case010

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case009/) · [Next](../Case011/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_Monitor component shall define vertical acceleration as 100.0, expected impact time as 15.0, and recovery time as 5.0. The GCAS_Monitor_impl implementation shall calculate the altitudeFromGround variable by invoking the Agree_Nodes::height function using the values of the altitude input port, the verticalVelocity input port, and a minimum height time of 0.5 seconds. Furthermore, the implementation shall guarantee that when the altitude input port value is less than or equal to 30.0 or the calculated altitudeFromGround value is less than or equal to 500.0, the gcasRequested output signal must be true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 1 → 0 | 1 | 181.56 | 16,359 | 4.175 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 8 → 8 | 0 | 61.37 | 3,966 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 186.04 | 23,238 | 4.050 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 59.69 | 4,141 | 2.675 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 335.79 | 45,522 | 2.975 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 197.72 | 25,608 | 3.225 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 10 | 5 | 373.82 | 46,316 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 9 → 8 | 5 | 420.18 | 37,842 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 9 → 0 | 1 | 204.07 | 22,743 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 1 → 0 | 1 | 201.02 | 16,254 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 17 → 0 | 2 | 250.80 | 25,599 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 7 → 0 | 1 | 202.74 | 15,395 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.94 | 6,500 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 1 → 0 | 1 | 130.06 | 11,340 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 7 → 0 | 2 | 246.55 | 40,606 | — |
