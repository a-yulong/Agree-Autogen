# Case181

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case180/) · [Next](../Case182/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 161.26 | 14,618 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 59.86 | 7,061 | 3.975 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 190.28 | 32,264 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 272.03 | 14,595 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 240.98 | 28,248 | 4.875 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.83 | 50,066 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 180.99 | 13,408 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 159.99 | 15,512 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 189.86 | 16,254 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.85 | 8,309 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 163.09 | 11,480 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.85 | 6,550 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 123.91 | 12,211 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 164.66 | 12,972 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 242.54 | 21,810 | — |
