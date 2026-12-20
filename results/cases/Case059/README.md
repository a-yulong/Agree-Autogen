# Case059

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case058/) · [Next](../Case060/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The BSCU component shall define the implementation-level data routing and execution constraints for BSCU.BSCU_Impl. In the implementation layer, BSCU.BSCU_Impl shall route signal flow from Panel to COM1.Panel through panel_to_COM1 and control signal from COM1.CMD to MON1.CMD_From_COM through COM1_to_MON1. Additionally, BSCU.BSCU_Impl shall use immediate communication timing on connection panel_to_COM1, use immediate communication timing on connection COM1_to_MON1, use immediate communication timing on connection pedal_to_COM1, and use immediate communication timing on connection fail_to_COM1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 36 → 36 | 5 | 316.48 | 48,315 | 3.200 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 139.77 | 7,211 | 4.800 |
| Codestral-2508 · Full | Stage error | — | — | 4.68 | 4,165 | 3.200 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 89.56 | 8,968 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 28 → 28 | 5 | 1086.65 | 151,167 | 2.900 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 14 → 55 | 5 | 1177.65 | 193,171 | 3.650 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 27 → 13 | 5 | 605.20 | 105,139 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 28 → 27 | 5 | 452.74 | 111,762 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 28 → 24 | 5 | 434.95 | 92,331 | — |
| [Without model analysis](no_model.txt) | Failed validation | 12 → 18 | 5 | 409.95 | 92,964 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 27 → 17 | 5 | 848.29 | 140,779 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 36 → 83 | 5 | 543.15 | 138,691 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 27 → 13 | 5 | 429.47 | 114,222 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 29 → 29 | 5 | 320.89 | 68,492 | — |
| [Full AADL context](full_context.txt) | Failed validation | 36 → 31 | 5 | 531.99 | 159,695 | — |
