# AGREE-AutoGen

AGREE-AutoGen takes an English requirement and an Architecture Analysis & Design Language (AADL) model. It generates an Assume Guarantee REasoning Environment (AGREE) contract, inserts the annex into the selected component declaration and checks the resulting model.

[Experimental results](results/README.md) · [Benchmark inputs](data/README.md) · [Pipeline](docs/architecture.md) · [Experiment settings](experiments/README.md) · [中文使用说明](QUICKSTART_中文.md)

## Experimental results

[Compare 15 configurations](results/README.md), [find a case](results/cases/README.md) or open [Case003](results/cases/Case003/) to compare the generated models. The archived runs used an earlier input set. Each case includes the exact input texts used for that run.

## A case from the benchmark

[Case013](data/benchmark/cases/Case013) asks the separation assurance monitor to raise a request when both distance inputs equal 10.0. The [requirement](data/benchmark/cases/Case013/Case013_Req.txt) names three ports. The [AADL model](data/benchmark/cases/Case013/Case013_Base.txt) declares the two distances as inputs and `saRequested` as a Boolean output of `SA_Monitor`.

The [Requirement Analysis Agent](docs/requirement_hybrid.md) identifies the two conditions and the required response. The Model Analysis Agent locates the component and reads its interface. The generator uses these two analyses and the [knowledge base](knowledge_base/README.md) to write an AGREE annex. The integration agent selects the owning declaration. AADL Inspector and the AGREE validator then supply diagnostics for up to five repair rounds.

## Installation

The following commands use PowerShell and Python 3.12 on Windows x64. Run them from the repository root.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --require-hashes -r requirements-frontend-win-py312.lock
python -m pip install -e ".[nlp,test]"
python scripts/install_requirement_frontend_models.py
```

The installer checks the six English parser files against their SHA-256 digests. To reuse a local model directory, pass `--from-local C:/path/to/model-root`. See [local parsing](docs/requirement_frontend.md) for model paths and the parser interface.

## Inspect the inputs

This command copies the two input files and writes a configuration report. It runs locally without a model endpoint or external validators.

```powershell
$case = "data/benchmark/cases/Case013"
python scripts/run_files.py --requirement "$case/Case013_Req.txt" --aadl "$case/Case013_Base.txt" --output-dir outputs/check/Case013 --dry-run
```

## Generate a contract

Set the endpoint, model and API key in the current shell. The [validator setup](docs/validator_setup.md) covers JDK 17, OSATE with AGREE, and AADL Inspector.

```powershell
$env:AGREE_MODEL_BASE_URL = "https://api.example.com/v1"
$env:AGREE_MODEL_NAME = "your-model"
$env:AGREE_MODEL_API_KEY = [System.Net.NetworkCredential]::new("", (Read-Host "API key" -AsSecureString)).Password
$env:JAVA_HOME = "C:\path\to\jdk17"
$env:OSATE_HOME = "C:\path\to\osate"
$env:AADL_INSPECTOR_PATH = "C:\path\to\AADLInspector.exe"
.\tools\agree-validator\build.ps1

$case = "data/benchmark/cases/Case013"
python scripts/run_files.py --requirement "$case/Case013_Req.txt" --aadl "$case/Case013_Base.txt" --output-dir outputs/E2/Case013 --setting E2
```

Open `outputs/E2/Case013/report.json` to inspect the outcome. The runner saves the input pair, the generated model when available, and a [per-stage report](docs/result_schema.md). Each configuration and case should have its own output directory.

## Implementation

| Component | Entry point |
| --- | --- |
| File inputs and command-line options | [run_files.py](scripts/run_files.py) |
| Agent order and repair loop | [orchestrator.py](src/agree_autogen/refactor/orchestrator.py) |
| Agent calls and source edits | [agents.py](src/agree_autogen/refactor/agents.py) · [prompt templates](prompts/README.md) |
| Retrieval and ranking | [rag_bundle.py](src/agree_autogen/refactor/rag_bundle.py) |
| Validation | [Python runner](src/agree_autogen/refactor/validation.py) · [Java CLI](tools/agree-validator/) |
| Configuration | [Runtime options](configs/README.md) · [environment variables](.env.example) |

For local checks, see [Contributing](CONTRIBUTING.md). Citation metadata is in [CITATION.cff](CITATION.cff). The project uses the [MIT license](LICENSE). Third-party files retain their own notices.
