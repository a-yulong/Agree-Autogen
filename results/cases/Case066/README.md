# Case066

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case065/) · [Next](../Case067/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The AOCSprocessing component shall define the implementation-level signal routing for AOCSprocessing.others. In the implementation layer, AOCSprocessing.others shall route signal flow from TCP.nominal_attitude to ACF.nominal_attitude through Cnx1 and signal flow from TCP.nominal_orbit to OCF.nominal_orbit through Cnx2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 10 → 8 | 5 | 407.91 | 74,900 | 3.625 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 88.39 | 6,829 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 5 | 5 | 420.29 | 82,950 | 3.450 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 2 → 7 | 5 | 536.69 | 64,065 | 2.950 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 234.23 | 9,659 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 2 | 5 | 770.54 | 208,480 | 4.475 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 2 → 6 | 5 | 364.52 | 68,876 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 8 | 5 | 368.64 | 77,632 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 9 | 5 | 380.30 | 77,352 | — |
| [Without model analysis](no_model.txt) | Failed validation | 12 → 6 | 5 | 491.99 | 78,533 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 10 → 8 | 5 | 476.80 | 69,837 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 2 → 6 | 5 | 420.50 | 69,551 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 12 → 16 | 5 | 330.70 | 63,425 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 6 → 12 | 5 | 317.27 | 42,640 | — |
| [Full AADL context](full_context.txt) | Failed validation | 10 → 8 | 5 | 445.80 | 87,852 | — |
