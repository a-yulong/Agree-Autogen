# Case413

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case412/) · [Next](../Case414/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The speed component shall bound the sp output at every evaluation step. The sp value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 129.47 | 6,782 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 41.20 | 2,895 | 4.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 148.23 | 11,787 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 131.99 | 7,037 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 252.28 | 26,331 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 160.40 | 44,714 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 1 → 0 | 1 | 187.17 | 10,246 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 1 → 0 | 1 | 169.73 | 14,077 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 1 → 0 | 1 | 154.43 | 15,597 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 1 → 0 | 2 | 181.23 | 15,112 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 93.51 | 6,036 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.06 | 5,259 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 5 | 309.11 | 20,832 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 1 → 0 | 1 | 129.09 | 8,898 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 96.43 | 7,106 | — |
