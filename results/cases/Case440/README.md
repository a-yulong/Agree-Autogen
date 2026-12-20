# Case440

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case439/) · [Next](../Case441/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Vitesse_Air component shall bound the V_Air_Output output at every evaluation step. The V_Air_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 174.73 | 11,921 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 44.93 | 14,953 | 4.350 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 181.39 | 12,319 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 52.60 | 3,126 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 160.85 | 12,526 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 253.80 | 67,612 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 180.33 | 10,285 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 175.28 | 13,711 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 182.93 | 15,529 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 151.96 | 11,621 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 132.53 | 10,896 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 158.92 | 10,609 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 132.64 | 7,934 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 138.45 | 8,370 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 153.79 | 16,387 | — |
