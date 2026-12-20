# Contributing

Use the [installation instructions](README.md#installation) to install the Python dependencies and local parser models. Run the offline suite from the repository root.

```powershell
python -m pytest -q
```

The benchmark, knowledge and orchestration tests can also run without the parser models.

```powershell
python -m pytest -q tests/test_benchmark.py tests/test_knowledge_release.py tests/test_pipeline_order.py tests/test_report_guard.py
```

In a pull request, identify the affected module, explain the change and list the checks you ran. Keep credentials, local paths, downloaded weights and run outputs out of the commit. Preserve source notices when adding model libraries.
