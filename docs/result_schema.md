# Run output

[run_files.py](../scripts/run_files.py) copies the supplied files to `requirement.txt` and `input.aadl` under `--output-dir`. A dry run writes `dry_run_report.json`. A pipeline run writes `report.json` and copies the final AADL file to `final_output.aadl` when available.

## Reading a report

Start with `stage` and `success` in `report.json`. If the runner stops during input checks, configuration or startup, inspect `errors` or `error`. Once the pipeline returns, `case_result` contains the case report. For a pair of benchmark files the report retains their case number. Other filenames default to Case001. The same fields appear directly in the case directory’s `Report/CaseNNN_report.json`.

| Case field | Meaning |
| --- | --- |
| `case_num`, `case_letter`, `setting` | Case identifier, optional variant and pipeline setting |
| `target_component` | Component selected for analysis, if resolved |
| `stage_error` | Exception text when a stage stops before the usual report is complete |
| `success` | Overall outcome recorded by the pipeline |
| `validator_success` | Whether the final validation outcome contains no AADL or AGREE errors |
| `has_agree_annex` | Whether the output contains an AGREE annex with a recognized declaration |
| `generation_valid`, `generation_failure_reason` | Reserved fields, initialized to true and an empty string |
| `initial_error_count` | AADL and AGREE errors before repair |
| `final_error_count` | Remaining validator errors plus any generation error |
| `repair_count`, `repair_history` | Number of attempted rounds and the outcome of each attempt |
| `validation_summary` | Validator execution flags, error and warning counts, and report paths |
| `runtime`, `token_stats` | Case duration in seconds and prompt, completion and total token counts |
| `modules`, `rag_bundles`, `artifacts` | Enabled stages, retrieval records and files or content produced during the run |

A stage exception can leave the repair count and validation summary absent. For completed runs the generation flag stays at its default, so `success` reflects the two validators. Read `has_agree_annex` separately. An AADL model can pass the validators even if it contains no AGREE contract. Compare the input and output to check what changed.

## Files in the case report directory

| File | Contents |
| --- | --- |
| `CaseNNN_requirement.txt`, `CaseNNN_input.aadl` | Requirement and main model passed to the pipeline |
| `requirement_analysis.json`, `model_analysis.json` | Results from the enabled analysis stages |
| `agree_generator_output.txt` | Candidate annex before integration |
| `CaseNNN_initial.txt` | First complete model sent for validation |
| `repair_round_N.aadl` | Model produced by a repair attempt |
| `CaseNNN_fixed.txt` | Last model produced, including the direct output in E1 |
| `CaseNNN_final.aadl` | Final integrated model for E2–E7 |
| `CaseNNN_failure_partial.txt` | Available model text when a stage raises an exception |

The [orchestrator](../src/agree_autogen/refactor/orchestrator.py) writes files as each stage completes. The [report writer](../src/agree_autogen/refactor/reporting.py) assembles the case fields.
