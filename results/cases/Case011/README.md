# Case011

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case010/) · [Next](../Case012/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_Monitor component shall define vertical acceleration as 100.0, expected impact time as 15.0, and recovery time as 5.0. In its implementation, the altitudeFromGround variable shall be computed by invoking the Agree_Nodes::height function using the current altitude, vertical velocity, and a minimum height time of 0.5 seconds. Furthermore, the component must guarantee that when the altitude input is less than or equal to 30.0 or the computed altitudeFromGround is less than or equal to 500.0, the gcasRequested output signal shall be true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 1 → 0 | 1 | 193.91 | 16,276 | 3.750 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 8 → 8 | 0 | 61.23 | 3,972 | 4.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 196.00 | 23,317 | 4.175 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 52.79 | 4,110 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 213.89 | 24,809 | 3.400 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 1 → 0 | 1 | 521.02 | 47,013 | 3.700 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 1 | 5 | 381.42 | 43,283 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 1 → 0 | 1 | 167.74 | 17,406 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 172.90 | 20,190 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 1 | 178.33 | 19,277 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 4 → 0 | 1 | 209.52 | 13,684 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 167.14 | 6,664 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 1 → 0 | 1 | 162.24 | 11,084 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 15 → 16 | 5 | 308.07 | 37,785 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 236.12 | 26,080 | — |
