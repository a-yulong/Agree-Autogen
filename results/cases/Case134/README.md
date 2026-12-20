# Case134

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case133/) · [Next](../Case135/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 129.10 | 7,787 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 9 → 9 | 0 | 49.55 | 3,421 | 3.225 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 154.81 | 15,545 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 63.03 | 3,988 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 317.93 | 48,541 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 152.97 | 44,990 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 102.24 | 6,840 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 95.51 | 9,153 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 98.81 | 10,118 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.67 | 6,618 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.48 | 7,013 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.84 | 5,717 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.61 | 5,729 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.33 | 6,402 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 134.15 | 13,756 | — |
