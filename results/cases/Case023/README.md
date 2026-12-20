# Case023

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case022/) · [Next](../Case024/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The controller component shall define boolean variables heating_request and cooling_request. The heating_request shall be true if and only if the user_request contains a heating command and does not contain a cooling command. Likewise, the cooling_request shall be true if and only if the user_request contains a cooling command and does not contain a heating command. The controller shall ensure that: the heater_on output is true only if heating_request is true and the temperature input is less than or equal to 20 degrees; the cooler_on output is true only if cooling_request is true and the temperature input is greater than 0 degrees.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 10 → 1 | 5 | 509.65 | 42,517 | 4.950 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 28 → 28 | 0 | 61.48 | 1,930 | 4.175 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 153.76 | 16,510 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 54.32 | 0 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 443.28 | 46,982 | 4.650 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 251.08 | 15,998 | 3.525 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 12 → 1 | 5 | 356.14 | 42,716 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 10 → 1 | 5 | 358.23 | 49,255 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 115.99 | 11,574 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 105.02 | 8,264 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 12 → 0 | 4 | 287.99 | 39,145 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 151.02 | 12,567 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.91 | 6,578 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 105.10 | 7,699 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 116.21 | 11,879 | — |
