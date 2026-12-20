# Case159

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case158/) · [Next](../Case160/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 135.45 | 6,926 | 4.900 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 93.93 | 3,419 | 3.400 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 116.74 | 7,334 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 150.10 | 7,086 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 135.55 | 12,926 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 148.28 | 44,191 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 106.12 | 6,010 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 127.58 | 7,372 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 122.21 | 8,020 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 1 | 146.18 | 11,794 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 103.29 | 6,023 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 3 → 0 | 1 | 137.39 | 10,492 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 90.50 | 4,697 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 105.67 | 5,737 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 264.84 | 20,428 | — |
