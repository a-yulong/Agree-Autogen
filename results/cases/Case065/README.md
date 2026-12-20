# Case065

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case064/) · [Next](../Case066/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The AOCSprocessing component shall define the implementation-level signal routing for AOCSprocessing.others. In the implementation layer, AOCSprocessing.others shall route signal flow from TCP.nominal_attitude to ACF.nominal_attitude through Cnx1 and signal flow from TCP.nominal_orbit to OCF.nominal_orbit through Cnx2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 3 | 337.59 | 52,646 | 2.900 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 70.03 | 6,829 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 14 | 5 | 342.54 | 80,774 | 3.250 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 6 → 8 | 5 | 668.28 | 73,094 | 3.350 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 237.43 | 9,643 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 6 | 5 | 1040.36 | 147,905 | 3.975 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 6 → 8 | 5 | 415.60 | 68,255 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 8 | 5 | 395.28 | 72,418 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 2 → 18 | 5 | 365.83 | 84,650 | — |
| [Without model analysis](no_model.txt) | Failed validation | 21 → 8 | 5 | 365.54 | 76,402 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 6 → 3 | 5 | 603.39 | 76,664 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 16 → 6 | 5 | 460.30 | 73,377 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 2 → 6 | 5 | 346.96 | 54,857 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 6 → 26 | 5 | 328.69 | 46,096 | — |
| [Full AADL context](full_context.txt) | Failed validation | 8 → 8 | 5 | 393.73 | 84,089 | — |
