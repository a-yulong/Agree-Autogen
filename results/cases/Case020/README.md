# Case020

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case019/) · [Next](../Case021/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The temperature_sensor component shall ensure that the value of its output port dataout remains within the closed interval [0, 20]. Additionally, the component shall maintain an internal variable k, initialized to 10, which updates each cycle according to the following rule: if the previous cycle's k value is greater than or equal to 20, then k shall be decremented by 1; if the previous cycle's k value is less than or equal to 0, then k shall be incremented by 1; otherwise, k shall remain unchanged. An assertion shall be included to verify that the value of the output port dataout matches the current value of the internal variable k.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 10 → 0 | 5 | 465.82 | 41,001 | 3.650 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 53.99 | 1,939 | 3.175 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 135.57 | 8,342 | 4.025 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 63.59 | 3,791 | 2.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 281.39 | 35,486 | 3.675 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 241.73 | 15,395 | 3.325 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 1 | 5 | 389.17 | 29,578 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 16 → 2 | 5 | 351.81 | 43,661 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 32 → 0 | 2 | 220.21 | 31,209 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 122.56 | 7,925 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 34 → 0 | 1 | 170.93 | 17,624 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 4 → 4 | 5 | 369.95 | 38,446 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 24 → 3 | 5 | 309.85 | 31,180 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 12 → 12 | 5 | 298.74 | 29,138 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 154.88 | 12,323 | — |
