# Case053

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case052/) · [Next](../Case054/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The top_level system component must satisfy environment assumptions that the system-wide input signal Input is strictly less than 10, and must provide guarantees that the system-wide output signal Output is strictly less than 50.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 9 | 0 | 129.30 | 7,980 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 17 → 17 | 0 | 47.26 | 1,195 | 4.875 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 183.04 | 21,916 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 9 | 0 | 148.58 | 8,361 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 73.61 | 7,432 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 9 | 0 | 163.03 | 10,949 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 9 | 0 | 105.37 | 6,848 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 9 | 0 | 106.10 | 9,050 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 9 | 0 | 101.80 | 9,618 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 9 | 0 | 102.72 | 6,212 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 9 | 0 | 96.93 | 6,507 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 9 | 0 | 86.02 | 5,107 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 9 | 0 | 99.72 | 5,589 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 9 | 0 | 100.26 | 6,722 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 9 | 0 | 122.23 | 9,424 | — |
