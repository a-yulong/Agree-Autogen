# Case157

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case156/) · [Next](../Case158/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 140.41 | 7,854 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 52.34 | 3,408 | 4.425 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 112.20 | 8,590 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 170.81 | 8,172 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 151.42 | 16,703 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 208.78 | 45,958 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 125.08 | 6,928 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 106.01 | 9,203 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.48 | 10,139 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.36 | 6,431 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.10 | 6,977 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.19 | 5,596 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 105.50 | 5,749 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.25 | 6,516 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 163.81 | 13,673 | — |
