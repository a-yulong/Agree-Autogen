# Case017

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case016/) · [Next](../Case018/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Aviate_Decider component shall maintain an internal variable numberServicesTrue that counts the total number of currently active service requests, where an active request is defined as a true value among the following inputs: inpGCASM, inpSAM, inpACASM, inpGFM, inpWxM, and inpFLS. The component shall implement dynamicDecide logic such that when inpGCASImpact is greater than inpACASImpact and the sum of inpGCASRecovery and inpACASRecovery is sufficient to prevent a secondary collision, the decision shall be ACAS; otherwise, the decision shall be GCAS. The final output outDec shall be set to the dynamic decision result when numberServicesTrue is greater than or equal to 2; otherwise, outDec shall default to a static priority-based value.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 167.01 | 10,253 | 3.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 53.26 | 4,143 | 4.175 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 2 → 2 | 5 | 320.26 | 61,600 | 3.975 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 79.68 | 4,860 | 2.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 7 | 5 | 445.25 | 70,000 | 2.825 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 8 → 0 | 1 | 468.28 | 41,472 | 3.450 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 31 → 0 | 2 | 286.74 | 33,817 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 135.78 | 11,540 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 13 → 0 | 1 | 191.81 | 25,465 | — |
| [Without model analysis](no_model.txt) | Failed validation | 47 → 1 | 5 | 483.47 | 63,879 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 21 → 12 | 5 | 556.70 | 82,979 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 128.85 | 7,055 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 105.44 | 7,832 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 12 → 12 | 5 | 344.23 | 43,382 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 264.24 | 19,133 | — |
