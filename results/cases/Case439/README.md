# Case439

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case438/) · [Next](../Case440/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Tension component shall bound the T_Output output at every evaluation step. The T_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 179.57 | 11,616 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 61.69 | 15,001 | 3.500 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 174.25 | 12,309 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 215.55 | 11,470 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 191.69 | 12,627 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 263.23 | 67,715 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 171.92 | 10,092 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 189.86 | 13,327 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 197.91 | 15,476 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 166.24 | 11,295 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 139.48 | 10,710 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 2 | 221.55 | 18,352 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 129.00 | 7,773 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 127.83 | 8,085 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 147.95 | 15,871 | — |
