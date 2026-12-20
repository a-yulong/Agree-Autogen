# Case046

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case045/) · [Next](../Case047/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The top_level system must define an internal state variable mode. The environment assumes that the input signal Input is strictly less than 10. The system must guarantee that the state variable mode is always greater than or equal to 0, and that the output signal Output is strictly less than 50. In the implementation layer top_level.Impl, the input Input must be forwarded to the subsystem A_sub. The output of A_sub must be connected to both B_sub and C_sub as inputs. The output of B_sub must be connected to the second input of C_sub. The output of C_sub must drive the output Output of top_level. Additionally, the internal state variable mode of C_sub must be assigned to the state variable mode of top_level.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 4 → 0 | 2 | 223.05 | 24,878 | 3.725 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 39.31 | 1,046 | 3.300 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 4 → 0 | 3 | 190.80 | 26,920 | 3.800 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 4 → 0 | 2 | 287.30 | 25,307 | 3.900 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 57.55 | 0 | 2.925 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 6 | 0 | 225.68 | 14,663 | 3.775 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 2 | 200.63 | 23,335 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 4 → 0 | 2 | 191.20 | 27,436 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 4 → 0 | 2 | 222.00 | 28,153 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 4 → 0 | 2 | 183.30 | 20,812 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 63 → 41 | 5 | 549.27 | 82,154 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 47 → 0 | 5 | 589.98 | 50,288 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 4 → 0 | 2 | 246.96 | 18,249 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 4 → 6 | 5 | 332.10 | 29,821 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 26 → 0 | 2 | 225.35 | 28,347 | — |
