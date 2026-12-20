# Case437

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case436/) · [Next](../Case438/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Compas component shall bound the Compas_Output output at every evaluation step. The Compas_Output value shall be greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 181.73 | 11,603 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 56.80 | 14,893 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 158.07 | 12,446 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 226.56 | 11,253 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 219.70 | 12,474 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 310.45 | 70,622 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 189.35 | 10,270 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 176.10 | 13,605 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 179.88 | 15,583 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 144.59 | 11,403 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 147.58 | 10,797 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 150.01 | 10,656 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 130.68 | 7,779 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 130.56 | 8,214 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 20 → 0 | 1 | 158.60 | 17,403 | — |
