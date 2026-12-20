# Case022

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case021/) · [Next](../Case023/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The controller component shall define the boolean variables heating_request and cooling_request. The heating_request shall be true if and only if the user_request contains a heating command and does not contain a cooling command. Likewise, the cooling_request shall be true if and only if the user_request contains a cooling command and does not contain a heating command. Additionally, the controller shall ensure through assertions that: the heater_on output is true only if heating_request is true and the tempin input is less than or equal to 20 degrees; the cooler_on output is true only if cooling_request is true and the tempin input is greater than 0 degrees.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 214.45 | 9,357 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 17 → 17 | 0 | 37.90 | 1,936 | 4.175 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 353.79 | 43,383 | 3.875 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 12 → 0 | 1 | 235.75 | 18,776 | 2.900 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 356.94 | 46,672 | 4.275 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 333.44 | 19,364 | 3.975 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 8 → 1 | 5 | 344.34 | 41,272 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 8 → 1 | 5 | 354.40 | 48,349 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 12 → 0 | 1 | 195.83 | 21,868 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 1 | 5 | 382.84 | 43,206 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 20 → 0 | 1 | 185.40 | 17,988 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 12 → 0 | 1 | 171.13 | 14,866 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 110.86 | 6,587 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 105.18 | 7,921 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 177.48 | 12,536 | — |
