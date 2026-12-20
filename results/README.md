# Experimental results

[Summary CSV](summary.csv) · [Find a case](cases/README.md) · [Ratings](ratings.csv) · [Configuration guide](../experiments/README.md)

The archive covers 15 configurations and 459 case IDs per configuration. The runs used 159 distinct requirement–AADL pairs across those IDs. Each [case folder](cases/) contains the requirement and model supplied to the run. The [current benchmark](../data/README.md) has revised inputs, so use the files here to interpret the results.

Open [Case003](cases/Case003/) to compare all 15 outputs for one requirement. The full Qwen run reported 11 errors on the first check and passed after one repair.

## Validation

Select a row label to open its 459 case records. Each row counts 459 runs. The total combines passes before and after repair. The [summary CSV](summary.csv) also gives mean runtime and token use across all 459 runs, including stage errors.

| Configuration | Passed without repair | Passed after repair | Failed validation | Stage errors | Total passed |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](runs/full.csv) | 323 | 68 | 68 | 0 | 391 (85.19%) |
| [Qwen3-Coder · Direct](runs/direct.csv) | 177 | 0 | 280 | 2 | 177 (38.56%) |
| [Codestral-2508 · Full](runs/codestral.csv) | 211 | 156 | 84 | 8 | 367 (79.96%) |
| [Llama-3.1-70B-Instruct · Full](runs/llama.csv) | 277 | 29 | 58 | 95 | 306 (66.67%) |
| [Gemma-3-27B-IT · Full](runs/gemma.csv) | 0 | 232 | 98 | 129 | 232 (50.54%) |
| [GPT-5.4 · Full](runs/gpt.csv) | 372 | 34 | 53 | 0 | 406 (88.45%) |
| [Retrieval depth 1/1/1](runs/k1.csv) | 309 | 74 | 76 | 0 | 383 (83.44%) |
| [Retrieval depth 5/5/5](runs/k5.csv) | 317 | 73 | 69 | 0 | 390 (84.97%) |
| [Retrieval depth 7/7/7](runs/k7.csv) | 309 | 75 | 74 | 1 | 384 (83.66%) |
| [Without model analysis](runs/no_model.csv) | 284 | 101 | 74 | 0 | 385 (83.88%) |
| [Without requirement analysis](runs/no_requirement.csv) | 307 | 87 | 64 | 1 | 394 (85.84%) |
| [Without either analysis agent](runs/no_dual.csv) | 290 | 103 | 66 | 0 | 393 (85.62%) |
| [Without retrieval summaries](runs/raw_rag.csv) | 316 | 73 | 69 | 1 | 389 (84.75%) |
| [Without agent strategy guidance](runs/no_guidance.csv) | 321 | 53 | 84 | 1 | 374 (81.48%) |
| [Full AADL context](runs/full_context.csv) | 268 | 120 | 69 | 2 | 388 (84.53%) |

The Qwen runs use Qwen3-Coder-30B-A3B-Instruct. The full Qwen run also serves as the 3/3/3 retrieval setting and the baseline for the ablations. The three retrieval limits apply to Ksyn, Kexp and Kdef, in that order.

A pass records the final validator outcome. The CSV files list error counts from the first and last checks, repair rounds, seconds and tokens. Output paths are relative to this directory. Stage errors account for 240 records without a final output. The remaining 6,645 records include the final output path. GPT-5.4 outputs come from the saved evaluation inputs.

## Rubric scores

The [ratings table](ratings.csv) contains two sets of five ratings for each case in six configurations. The columns `r1_d1` through `r1_d5` and `r2_d1` through `r2_d5` follow the same dimension order. Requirement fidelity, architectural grounding, formalization adequacy, control of unsupported content and reviewability carry weights of 35%, 25%, 20%, 10% and 10%.

The score averages the two weighted ratings. Semantic usability requires a score of at least 4 out of 5 and a mean of at least 3 on each dimension. The “Both” column counts cases that meet this threshold and pass final validation. The means include the recorded ratings for empty outputs, identified by `output_present = 0` in the CSV.

| Configuration | Mean score | Semantically usable | Both | Empty outputs |
| --- | ---: | ---: | ---: | ---: |
| Qwen3-Coder · Full (3/3/3) | 4.645 | 378 | 335 | 0 |
| Qwen3-Coder · Direct | 4.155 | 251 | 76 | 2 |
| Codestral-2508 · Full | 4.677 | 397 | 344 | 8 |
| Llama-3.1-70B-Instruct · Full | 4.381 | 316 | 284 | 95 |
| Gemma-3-27B-IT · Full | 4.267 | 288 | 210 | 129 |
| GPT-5.4 · Full | 4.779 | 415 | 376 | 0 |
