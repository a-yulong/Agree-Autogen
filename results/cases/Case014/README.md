# Case014

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case013/) · [Next](../Case015/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ACAS_Monitor component shall set the system collision time constant to 8.0 and the recovery time constant to 5.0. When the value of the distance input port is less than or equal to 10.0 feet, the ACAS_Monitor component shall ensure that the acasRequested output port is assigned the Boolean value true. During simulation, the estimated time value of the outImpact output port shall transition from zero to the constant collision time constant value of 8.0, and the estimated time value of the outRecovery output port shall transition from zero to the constant recovery time constant value of 5.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 137.91 | 8,786 | 3.800 |
| Qwen3-Coder · Direct | Stage error | — | — | 51.97 | 0 | 2.775 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 117.43 | 9,532 | 3.875 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 2 → 4 | 5 | 474.63 | 46,678 | 4.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 324.89 | 46,248 | 3.875 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 265.97 | 13,876 | 4.350 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 142.28 | 7,792 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 183.47 | 17,725 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 130.38 | 11,127 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 132.12 | 8,460 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 6 → 0 | 1 | 197.13 | 15,333 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 141.28 | 13,912 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.88 | 6,523 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 103.40 | 6,840 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 6 → 0 | 1 | 278.43 | 27,908 | — |
