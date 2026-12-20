# Case092

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case091/) · [Next](../Case093/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRU component shall define the implementation-level data routing and execution constraints for ADIRU.impl. In the implementation layer, ADIRU.impl shall route signal flow from acc_pr.acc1_output to acc_hm_pr.acc1_input through C1 and signal flow from acc_pr.acc2_output to acc_hm_pr.acc2_input through C2. The deployment mapping shall bind acc_pr to processor main_cpu.part1, bind acc_hm_pr to processor main_cpu.part2, bind ADIRUp_pr to processor main_cpu.part3, and bind SHM_pr to processor main_cpu.part4.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 34 → 0 | 5 | 521.27 | 92,805 | 4.675 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 100.51 | 17,992 | 4.700 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 17 → 0 | 1 | 201.83 | 32,541 | 4.800 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 34 → 2 | 5 | 562.67 | 73,238 | 3.425 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 1013.23 | 15,697 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 390.53 | 50,803 | 4.050 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 34 → 0 | 3 | 361.12 | 67,338 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 207.15 | 23,562 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 34 → 10 | 5 | 511.82 | 82,962 | — |
| [Without model analysis](no_model.txt) | Failed validation | 34 → 4 | 5 | 450.19 | 76,358 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 57 → 0 | 5 | 663.38 | 93,222 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 40 → 4 | 5 | 455.54 | 76,323 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 213.25 | 20,084 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 48 → 8 | 5 | 548.60 | 55,577 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 48 → 0 | 2 | 292.82 | 58,977 | — |
