# Case457

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case456/) · [Next](../Case458/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The B component shall operate under a bounded input condition for Beta3. The environment shall keep Beta3 greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 126.19 | 7,084 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 44.81 | 5,207 | 4.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 98.02 | 7,351 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 175.75 | 7,302 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 173.22 | 13,401 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 182.92 | 40,648 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 3 → 1 | 5 | 331.46 | 31,004 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 106.34 | 7,589 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 105.78 | 8,314 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.22 | 6,290 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 148.44 | 6,049 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 86.49 | 5,177 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 84.95 | 4,887 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 85.79 | 5,855 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 147.74 | 14,846 | — |
