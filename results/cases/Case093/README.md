# Case093

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case092/) · [Next](../Case094/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRU component shall define the implementation-level data routing and execution constraints for ADIRU.impl. In the implementation layer, ADIRU.impl shall route signal flow from acc_pr.acc1_output to acc_hm_pr.acc1_input through C1 and signal flow from acc_pr.acc2_output to acc_hm_pr.acc2_input through C2. The deployment mapping shall bind acc_pr to processor main_cpu.part1, bind acc_hm_pr to processor main_cpu.part2, bind ADIRUp_pr to processor main_cpu.part3, and bind SHM_pr to processor main_cpu.part4.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 34 → 0 | 3 | 387.96 | 69,717 | 4.900 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.37 | 17,994 | 4.700 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 40 → 0 | 3 | 296.92 | 66,772 | 4.800 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 34 → 33 | 5 | 634.10 | 88,458 | 3.475 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 515.98 | 15,938 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 243.04 | 62,645 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 34 → 34 | 5 | 424.45 | 77,759 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 36 → 0 | 2 | 495.57 | 56,850 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 56 → 8 | 5 | 738.44 | 88,380 | — |
| [Without model analysis](no_model.txt) | Failed validation | 16 → 16 | 5 | 482.10 | 71,300 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 41 → 0 | 3 | 492.12 | 62,973 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 42 → 1 | 5 | 450.48 | 62,162 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 36 → 20 | 5 | 601.65 | 80,481 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 34 → 6 | 5 | 340.22 | 46,314 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 48 → 0 | 1 | 239.74 | 37,847 | — |
