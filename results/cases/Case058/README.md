# Case058

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case057/) · [Next](../Case059/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The C component must guarantee that the value of its floating-point output signal Output is exactly equal to the sum of its two floating-point input signals Input1 and Input2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 6 | 0 | 108.06 | 6,675 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 42.66 | 903 | 3.950 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 6 | 0 | 97.22 | 7,055 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 6 | 0 | 127.64 | 7,003 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 7 | 5 | 201.62 | 20,014 | 4.850 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 6 | 0 | 171.70 | 23,080 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 6 | 0 | 90.69 | 5,783 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 6 | 0 | 100.19 | 7,780 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 6 | 0 | 92.55 | 8,252 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 6 | 0 | 121.66 | 6,134 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 6 | 0 | 98.58 | 5,852 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 6 | 0 | 87.14 | 5,046 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 6 | 0 | 91.87 | 4,502 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 6 | 0 | 91.24 | 5,508 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 6 | 0 | 120.21 | 8,570 | — |
