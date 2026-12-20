# Configuration

[run_files.py](../scripts/run_files.py) reads command-line options and process environment variables. Use `--setting` to select [E1–E7](../experiments/README.md). The YAML files summarize the defaults. The runner checks that the file named by `--config` exists and reads the settings from [config.py](../src/agree_autogen/refactor/config.py).

| File | What it records |
| --- | --- |
| [experiments.yaml](experiments.yaml) | Default setting and benchmark paths |
| [model.yaml](model.yaml) | Endpoint variables, request limits and retry settings |
| [rag.yaml](rag.yaml) | Retrieval mode, embedding model, chunk size and per-module limits |
| [validator.yaml](validator.yaml) | Validator locations and repair limit |

Set `AGREE_MODEL_BASE_URL`, `AGREE_MODEL_NAME` and `AGREE_MODEL_API_KEY` in the shell that starts the runner. The base URL ends at the API root, such as `https://api.example.com/v1`. Individual agents can set their own temperature and output budget. The default requirement analysis budget is 2,400 tokens with dependency parsing enabled.

[install_requirement_frontend_models.py](../scripts/install_requirement_frontend_models.py) reads [the Stanza file manifest](requirement_frontend_models.json), verifies each file against its recorded SHA-256 digest and installs [the resource registry](requirement_frontend_resources.json) as `resources.json`.
