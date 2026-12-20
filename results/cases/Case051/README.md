# Case051

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case050/) · [Next](../Case052/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The C component must guarantee that the value of its output port Output is exactly equal to the sum of the values of its input ports Input1 and Input2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 9 | 0 | 113.83 | 6,612 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 50.93 | 1,174 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 9 | 0 | 96.40 | 7,079 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 9 | 0 | 131.50 | 7,183 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 82.08 | 1,450 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 9 | 0 | 200.44 | 10,171 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 9 | 0 | 104.39 | 5,745 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 9 | 0 | 98.85 | 7,853 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 9 | 0 | 122.41 | 8,390 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 9 | 0 | 120.56 | 6,040 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 9 | 0 | 98.99 | 5,881 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 9 | 0 | 90.96 | 5,299 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 9 | 0 | 92.52 | 4,528 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 9 | 0 | 92.60 | 5,370 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 9 | 0 | 112.13 | 9,541 | — |
