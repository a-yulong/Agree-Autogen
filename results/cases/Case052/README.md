# Case052

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case051/) · [Next](../Case053/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The C component must guarantee that the value of its output signal Output is exactly equal to the sum of its input signals Input1 and Input2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 9 | 0 | 118.42 | 6,689 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 16 → 16 | 0 | 39.41 | 1,157 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 9 | 0 | 91.54 | 7,070 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 9 | 0 | 138.39 | 7,084 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 10 | 5 | 448.43 | 36,669 | 4.850 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 9 | 0 | 159.52 | 10,013 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 9 | 0 | 112.75 | 5,746 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 9 | 0 | 95.38 | 7,850 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 9 | 0 | 95.84 | 8,347 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 9 | 0 | 128.21 | 6,110 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 9 | 0 | 103.67 | 5,879 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 9 | 0 | 87.09 | 5,132 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 9 | 0 | 97.52 | 4,519 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 9 | 0 | 98.21 | 5,487 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 9 | 0 | 109.65 | 9,308 | — |
