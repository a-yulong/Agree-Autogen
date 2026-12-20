# Validator setup

The pipeline runs AADL Inspector’s `Static.parse` service on the model and its dependencies. It then runs the standalone AGREE CLI for parsing, linking, type and scope checks.

Use JDK 17 and an OSATE installation with the AGREE plug-ins. Set `AADL_INSPECTOR_PATH` to a licensed AADL Inspector executable. On Windows, the runner acknowledges the Inspector’s demo-mode notice if it appears. It still requires a fresh Static.parse report for each check.

## Build

```powershell
$env:JAVA_HOME = "path\to\jdk17"
$env:OSATE_HOME = "path\to\osate"

.\tools\agree-validator\build.ps1
```

The build writes compiled classes to `tools/agree-validator/out/`.

## Run

```powershell
.\tools\agree-validator\run-validator.ps1 `
  -Workspace "<workspace-dir>" `
  -Project "<workspace-dir>\CaseProject" `
  -JavaHome $env:JAVA_HOME `
  -OsateHome $env:OSATE_HOME `
  -FocusFile "model.aadl" `
  -Output "<workspace-dir>\validation-report.json"
```

A clean run produces a JSON report like this one.

```json
{
  "infos": 0,
  "warnings": 0,
  "errors": 0,
  "issues": []
}
```

Files with validation errors produce diagnostic records and a failing validator exit status. Experiment scripts record these diagnostics as case outcomes.

## Dependencies and diagnostics

The [Python runner](../src/agree_autogen/refactor/validation.py) stages the model and its referenced packages in a temporary project. The [AGREE CLI](../tools/agree-validator/README.md) loads the shared libraries and reports diagnostics for the selected file. To supply additional packages, set `AGREE_AADL_LIB_DIRS` to their directories, separated by semicolons on Windows.

A missing or unreadable report stops the case with a stage error. Model diagnostics go to the repair agent when repair is enabled. See [run output](result_schema.md) for the report fields.
