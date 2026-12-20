# Case055

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case054/) · [Next](../Case056/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The environmental assumption requires that the input signal Input to the above_top top-level system component must be strictly less than 10. The guarantee statement specifies that the output signal Output from the above_top top-level system component must be strictly less than 55.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 9 | 0 | 119.81 | 7,625 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 12 → 12 | 0 | 46.43 | 1,216 | 4.200 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 9 | 0 | 103.63 | 7,951 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 9 | 0 | 157.03 | 7,987 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 10 | 5 | 446.79 | 42,903 | 4.950 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 9 | 0 | 194.71 | 15,315 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 9 | 0 | 103.66 | 6,531 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 9 | 0 | 117.31 | 8,827 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 9 | 0 | 104.04 | 9,213 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 9 | 0 | 88.84 | 6,447 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 9 | 0 | 100.01 | 6,296 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 9 | 0 | 87.69 | 5,102 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 9 | 0 | 103.80 | 5,240 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 9 | 0 | 104.79 | 6,299 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 9 | 0 | 118.19 | 9,715 | — |
