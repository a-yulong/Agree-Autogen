# Case042

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case041/) · [Next](../Case043/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Microwave_Control component shall define the implementation-level data routing and execution constraints for Microwave_Control.Impl. In the implementation layer, Microwave_Control.Impl shall route signal flow from clear to MC.clear through clear_TO_MC_clear and signal flow from clear to DC.clear through clear_TO_DC_clear. Additionally, Microwave_Control.Impl shall use immediate communication timing on connection clear_TO_MC_clear, use immediate communication timing on connection clear_TO_DC_clear, use immediate communication timing on connection start_TO_MC_start, and use immediate communication timing on connection kp_0_TO_DC_kp_0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 12 → 12 | 5 | 431.74 | 71,085 | 4.075 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 90.49 | 3,378 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 16 → 0 | 1 | 179.82 | 26,045 | 4.475 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 251.23 | 14,260 | 4.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 308.72 | 36,695 | 4.400 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 184.08 | 49,712 | 4.425 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 14 → 0 | 1 | 194.88 | 24,463 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 18 → 0 | 2 | 264.12 | 44,958 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 14 → 0 | 2 | 293.36 | 46,544 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 16 → 0 | 1 | 153.18 | 21,060 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 12 → 0 | 1 | 262.83 | 21,248 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 14 → 0 | 1 | 165.94 | 17,049 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 24 → 0 | 3 | 340.85 | 51,356 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 24 → 24 | 5 | 392.41 | 51,997 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 18 → 0 | 2 | 379.47 | 46,893 | — |
