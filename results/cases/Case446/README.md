# Case446

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case445/) · [Next](../Case447/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compteur component shall bound the Data_AilR_Output output at every evaluation step. The Data_AilR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 209.11 | 15,987 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 64.59 | 14,832 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 171.56 | 16,779 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 228.23 | 15,506 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 202.99 | 17,555 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 405.98 | 27,678 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 183.15 | 14,379 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 185.26 | 18,056 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 197.24 | 19,806 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 146.50 | 13,218 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 143.79 | 14,776 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 154.22 | 11,834 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 137.52 | 12,079 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 133.48 | 11,219 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 173.76 | 16,330 | — |
