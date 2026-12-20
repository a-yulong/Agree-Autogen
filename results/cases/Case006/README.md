# Case006

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case005/) · [Next](../Case007/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Supervisor component's timeToFailure output shall be equal to the minimum of the three subsystems' timeToFailure inputs: gcas_timeToFailure, tcas_timeToFailure, and geof_timeToFailure. The implementation shall invoke the composite_nodes library to calculate three concurrency factors using the concurrencyFactor function, where the inputs are the respective subsystems' recovery times (gcas_timeToRecovery, tcas_timeToRecovery, geof_timeToRecovery) and the system's timeToFailure. The resulting concurrency factors shall be assigned to the output ports p1, p2, and p3 respectively. Additionally, the system shall guarantee that the timeToFailure output is greater than the sum of the three subsystems' timeToRecovery inputs.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 197.59 | 23,067 | 4.175 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 9 → 9 | 0 | 40.87 | 3,668 | 3.600 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 8 → 0 | 3 | 281.47 | 46,859 | 3.800 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 8 → 6 | 5 | 513.55 | 56,728 | 4.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 227.49 | 30,291 | 3.575 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 152.79 | 46,566 | 4.175 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 8 → 0 | 1 | 337.83 | 21,185 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 1 | 192.70 | 25,168 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 2 | 207.78 | 34,654 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 1 | 5 | 341.66 | 49,132 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 175.03 | 15,658 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 175.56 | 14,377 | — |
| Without retrieval summaries | Stage error | — | — | 26.52 | 4,381 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 8 → 0 | 3 | 271.19 | 25,961 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 1 | 217.68 | 23,422 | — |
