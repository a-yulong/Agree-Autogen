# Case173

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case172/) · [Next](../Case174/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 147.53 | 9,185 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 152.60 | 7,083 | 3.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 120.56 | 9,695 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 189.34 | 9,316 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 191.12 | 18,145 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 158.15 | 45,623 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 124.03 | 8,101 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 154.03 | 10,211 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 145.27 | 10,529 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.53 | 7,024 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 119.64 | 8,031 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.50 | 6,187 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.62 | 6,864 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 106.76 | 7,585 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 204.34 | 23,246 | — |
