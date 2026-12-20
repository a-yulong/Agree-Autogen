# Case105

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case104/) · [Next](../Case106/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_hm_process component shall define the implementation-level signal routing for acc_hm_process.impl. In the implementation layer, acc_hm_process.impl shall route data flow from acc_HM.acc1_validated_dataout to v_acc1_dataout through C1 and data flow from acc_HM.acc2_validated_dataout to v_acc2_dataout through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 188.99 | 13,080 | 3.850 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 134.52 | 16,180 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 128.52 | 13,440 | 4.025 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 231.59 | 12,718 | 3.750 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 253.94 | 24,660 | 3.750 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 225.83 | 29,563 | 3.875 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 121.91 | 12,099 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 122.21 | 13,343 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 145.84 | 14,271 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 6 → 0 | 1 | 174.18 | 18,394 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 124.39 | 10,400 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 26 → 0 | 1 | 146.72 | 21,953 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 114.73 | 10,548 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 250.26 | 11,086 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 14 → 0 | 1 | 233.50 | 40,044 | — |
