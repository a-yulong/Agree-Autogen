# Case091

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case090/) · [Next](../Case092/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRU component shall define the implementation-level data routing and execution constraints for ADIRU.impl. In the implementation layer, ADIRU.impl shall route signal flow from acc_pr.acc1_output to acc_hm_pr.acc1_input through C1 and signal flow from acc_pr.acc2_output to acc_hm_pr.acc2_input through C2. The deployment mapping shall bind acc_pr to processor main_cpu.part1, bind acc_hm_pr to processor main_cpu.part2, bind ADIRUp_pr to processor main_cpu.part3, and bind SHM_pr to processor main_cpu.part4.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 36 → 6 | 5 | 507.24 | 88,266 | 4.050 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 70.55 | 17,992 | 4.575 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 6 | 5 | 386.92 | 66,174 | 3.650 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 50 → 50 | 5 | 727.22 | 99,634 | 3.800 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 733.91 | 85,075 | 4.800 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 247.02 | 61,695 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 36 → 36 | 5 | 513.89 | 94,169 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 34 → 0 | 1 | 289.25 | 38,685 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 34 → 6 | 5 | 731.79 | 101,055 | — |
| [Without model analysis](no_model.txt) | Failed validation | 36 → 20 | 5 | 463.90 | 78,464 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 34 → 34 | 5 | 513.13 | 94,806 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 39 → 38 | 5 | 405.65 | 81,107 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 34 → 0 | 1 | 412.51 | 32,153 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 48 → 38 | 5 | 460.56 | 53,730 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 48 → 0 | 1 | 226.07 | 37,954 | — |
