# Case015

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case014/) · [Next](../Case016/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ACAS_Monitor component shall set the system collision time constant to 8.0 and the recovery time constant to 5.0. When the value of the distance input port is less than or equal to 10.0 feet, the ACAS_Monitor component shall ensure that the acasRequested output port is true. During simulation, the value of the outImpact output port shall transition from 0.0 to the constant collision time constant value of 8.0, and the value of the outRecovery output port shall transition from 0.0 to the constant recovery time constant value of 5.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 137.59 | 8,744 | 4.075 |
| Qwen3-Coder · Direct | Stage error | — | — | 53.95 | 0 | 2.775 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 120.43 | 9,813 | 3.700 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 65.44 | 3,918 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 318.77 | 45,878 | 3.925 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 230.87 | 12,140 | 4.400 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 137.70 | 7,704 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 6 → 0 | 1 | 184.87 | 18,534 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 113.34 | 11,097 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 1 | 192.41 | 19,388 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 141.58 | 7,228 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 157.16 | 13,704 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.24 | 6,276 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 13 → 0 | 1 | 156.49 | 12,580 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 2 | 254.92 | 38,033 | — |
