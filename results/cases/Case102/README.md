# Case102

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case101/) · [Next](../Case103/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRU component shall define the implementation-level data routing and execution constraints for ADIRU.impl. In the implementation layer, ADIRU.impl shall route signal flow from acc_pr.acc1_output to acc_hm_pr.acc1_input through C1 and signal flow from acc_pr.acc2_output to acc_hm_pr.acc2_input through C2. The deployment mapping shall bind acc_pr to processor main_cpu.part1, bind acc_hm_pr to processor main_cpu.part2, bind ADIRUp_pr to processor main_cpu.part3, and bind SHM_pr to processor main_cpu.part4.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 50 → 2 | 5 | 664.89 | 83,719 | 4.625 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 61.90 | 15,835 | 4.575 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 22 → 3 | 5 | 439.58 | 80,521 | 4.500 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 52 → 24 | 5 | 719.67 | 96,777 | 3.625 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 180.97 | 15,156 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 2 | 5 | 645.04 | 202,859 | 4.625 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 38 → 8 | 5 | 474.00 | 91,057 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 50 → 10 | 5 | 461.68 | 97,276 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 36 → 2 | 5 | 559.71 | 94,445 | — |
| [Without model analysis](no_model.txt) | Failed validation | 38 → 38 | 5 | 391.41 | 80,414 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 46 → 45 | 5 | 421.11 | 92,020 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 41 → 2 | 5 | 767.51 | 72,181 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 36 → 7 | 5 | 430.86 | 68,981 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 36 → 38 | 5 | 385.35 | 53,696 | — |
| [Full AADL context](full_context.txt) | Failed validation | 38 → 4 | 5 | 484.31 | 91,303 | — |
