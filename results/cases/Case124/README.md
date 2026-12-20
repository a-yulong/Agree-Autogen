# Case124

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case123/) · [Next](../Case125/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The MAGNETO_SUB_wrapper component shall define the implementation-level signal routing for MAGNETO_SUB_wrapper.i. In the implementation layer, MAGNETO_SUB_wrapper.i shall route data flow from Spg.mag_out_data_x to Mag_Out_Data_X through P1 and data flow from Spg.mag_out_data_Y to Mag_Out_Data_Y through P2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 3 → 8 | 5 | 420.81 | 54,788 | 3.550 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 60.36 | 7,210 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 7 | 5 | 342.28 | 52,662 | 4.050 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 4 → 14 | 5 | 785.57 | 53,263 | 3.875 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 8 | 5 | 339.86 | 65,083 | 4.050 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 3 → 5 | 5 | 829.45 | 123,965 | 4.425 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 3 → 17 | 5 | 401.64 | 52,298 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 3 → 8 | 5 | 402.68 | 58,978 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 3 → 8 | 5 | 375.90 | 67,145 | — |
| [Without model analysis](no_model.txt) | Failed validation | 3 → 6 | 5 | 347.42 | 50,110 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 3 → 8 | 5 | 347.70 | 44,940 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 3 → 8 | 5 | 344.28 | 51,864 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 3 → 8 | 5 | 304.15 | 41,799 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 3 → 8 | 5 | 275.63 | 29,505 | — |
| [Full AADL context](full_context.txt) | Failed validation | 6 → 17 | 5 | 455.91 | 81,428 | — |
