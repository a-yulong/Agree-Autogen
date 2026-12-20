"""Check the text inputs and their path through the runner, offline."""
import re
import sys
from pathlib import Path

import pytest

from agree_autogen.case_runner import _collect_declared_component_names, extract_target_component
from agree_autogen.refactor.config import RuntimeConfig
from agree_autogen.refactor.orchestrator import RefactoredAgreeAutogenPipeline

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "data" / "benchmark" / "cases"
sys.path.insert(0, str(ROOT / "scripts"))
from run_files import _case_number, _check_inputs, _prepare_temp_case


def test_benchmark_inputs():
    assert sorted(f.name for f in CASES.iterdir()) == [f"Case{i:03d}" for i in range(1, 460)]
    requirements = {}
    models = set()
    for folder in sorted(CASES.iterdir()):
        label = folder.name
        model = folder / f"{label}_Base.txt"
        req = folder / f"{label}_Req.txt"
        assert set(folder.iterdir()) == {model, req}
        text = req.read_text(encoding="utf-8").strip()
        source = model.read_text(encoding="utf-8").strip()
        assert source and text, label
        key = " ".join(text.casefold().split())
        assert key not in requirements, (label, requirements.get(key))
        requirements[key] = label
        models.add(source)
        code = re.sub(r"--[^\n]*", "", source)
        assert not re.search(r"\bannex\s+agree\b", code, re.I), label
        target = extract_target_component(text, source)
        assert target in _collect_declared_component_names(source), (label, target)
    assert len(models) == 39


def test_named_subject_precedes_port_name():
    model = """system PumpCtrl
features
    WaterAlarm: in data port;
end PumpCtrl;
system WaterAlarm
end WaterAlarm;
"""
    requirement = "The PumpCtrl component shall stop the pump when WaterAlarm is true."
    assert extract_target_component(requirement, model) == "PumpCtrl"


def test_pair_identity(tmp_path):
    req = CASES / "Case138/Case138_Req.txt"
    model = CASES / "Case138/Case138_Base.txt"
    other = CASES / "Case139/Case139_Base.txt"
    staged = _prepare_temp_case(tmp_path, req, model)
    assert staged.name == "Case138"
    assert (staged / "Case138_Base.aadl").read_bytes() == model.read_bytes()
    assert (staged / "Case138_Req.txt").read_bytes() == req.read_bytes()
    assert not _check_inputs(req, other, None, tmp_path / "out")["ok"]
    with pytest.raises(ValueError, match="Case numbers differ"):
        _prepare_temp_case(tmp_path, req, other)
    assert _case_number(Path("spec.txt"), Path("model.aadl")) == "001"


def test_annex_detection(tmp_path):
    config = RuntimeConfig("", "offline", "mock", tmp_path, tmp_path / "out",
                           tmp_path / "knowledge", requirement_frontend="off")
    check = RefactoredAgreeAutogenPipeline(config)._has_nonempty_agree_annex
    assert not check("-- annex agree {** guarantee true; **};")
    assert not check("annex agree {** -- assume true;\n **};")
    assert not check("annex agree {** **};")
    assert check('annex agree {** guarantee "output": ready; **};')
