# Case067

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case066/) · [Next](../Case068/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The AOCSprocessing component shall define the implementation-level signal routing for AOCSprocessing.others. In the implementation layer, AOCSprocessing.others shall route signal flow from TCP.nominal_attitude to ACF.nominal_attitude through Cnx1 and signal flow from TCP.nominal_orbit to OCF.nominal_orbit through Cnx2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 15 → 8 | 5 | 382.73 | 74,816 | 3.400 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 52.32 | 6,829 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 7 | 5 | 348.46 | 77,983 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 6 → 12 | 5 | 477.14 | 68,046 | 3.225 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 3 → 9 | 5 | 577.26 | 73,174 | 4.425 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 6 | 5 | 1017.96 | 188,661 | 4.600 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 13 → 14 | 5 | 386.50 | 72,612 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 14 → 8 | 5 | 422.21 | 82,319 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 10 → 9 | 5 | 380.56 | 51,602 | — |
| [Without model analysis](no_model.txt) | Failed validation | 21 → 6 | 5 | 463.15 | 82,236 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 12 → 8 | 5 | 470.82 | 75,519 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 16 → 8 | 5 | 413.45 | 74,369 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 2 → 8 | 5 | 362.93 | 61,038 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 8 → 8 | 5 | 389.89 | 45,914 | — |
| [Full AADL context](full_context.txt) | Failed validation | 15 → 16 | 5 | 465.00 | 89,276 | — |
