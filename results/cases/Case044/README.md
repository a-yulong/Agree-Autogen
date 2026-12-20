# Case044

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case043/) · [Next](../Case045/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> Component B must satisfy the following environmental assumption: the input signal Input shall be strictly less than 20. Component B must also satisfy the following guarantee: the output signal Output shall always be less than the sum of the input signal Input and the constant 15 (Input + 15).

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 6 | 0 | 120.28 | 6,780 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 15 → 15 | 0 | 50.31 | 938 | 4.200 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 6 | 0 | 96.82 | 7,123 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 6 | 0 | 139.10 | 7,082 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 7 | 5 | 263.34 | 27,775 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 6 | 0 | 174.13 | 9,587 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 6 | 0 | 127.65 | 5,904 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 6 | 0 | 116.51 | 8,186 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 6 | 0 | 101.29 | 8,589 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 6 | 0 | 100.93 | 6,253 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 6 | 0 | 105.19 | 5,728 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 6 | 0 | 122.00 | 5,246 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 6 | 0 | 86.57 | 4,592 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 6 | 0 | 92.15 | 5,691 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 6 | 0 | 108.22 | 8,546 | — |
