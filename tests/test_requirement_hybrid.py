"""Real local parser and agent methods with network-forbidden mock replies."""
from copy import deepcopy
import json
from pathlib import Path
import socket
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from demo_requirement_hybrid import ROOT, RecordingRuntime, demonstrate, make_state
from agree_autogen.refactor.agents import AgreeGeneratorAgent, RequirementAnalystAgent
from agree_autogen.refactor.config import RuntimeConfig
from agree_autogen.refactor.state import DISABLED


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    def fail(*args, **kwargs):
        raise AssertionError("Hybrid integration tests forbid network access")
    monkeypatch.setattr(socket.socket, "connect", fail)
    monkeypatch.setattr(socket, "create_connection", fail)


@pytest.fixture
def example():
    return json.loads((ROOT / "tests/fixtures/hybrid_example.json").read_text(encoding="utf-8"))


def run_ra(tmp_path, example, response=None):
    runtime = RecordingRuntime(tmp_path, response if response is not None else example["simulated_response"])
    state = make_state(example)
    state.requirement_analysis = RequirementAnalystAgent(runtime).run(state, False)
    assert len(runtime.calls) == 1
    return runtime, state


def test_one_ra_call_and_atoms_flow_to_real_generator_and_repair(tmp_path):
    trace = demonstrate(tmp_path)
    assert trace["ra_call_count"] == 1
    assert [c["stage_name"] for c in trace["calls"]] == [
        "requirement_analyst", "agree_generator", "validation_repair_execute_round_1"]
    prompt = trace["calls"][0]["prompt"]
    assert trace["input"]["requirement"] in prompt
    assert trace["input"]["aadl"] in prompt
    hints = json.loads(prompt.split("Local predicate/role hints and original context:\n", 1)[1].split("\n\nAADL source, complete:", 1)[0])
    assert [c["predicate"] for c in hints["candidates"]] == ["exceeds", "locked", "inhibit", "illuminate"]
    assert set(hints) == {"candidates"}
    assert hints["candidates"][0]["roles"]["subject"] == ["the chamber pressure"]
    assert hints["candidates"][0]["roles"]["object"] == ["41"]
    assert "not" in hints["candidates"][1]["context"]
    assert '"name": "pressure"' in prompt and '"scalar": "real"' in prompt
    item = trace["analysis"]["items"][0]
    expected = trace["input"]["simulated_response"]["items"][0]
    assert item["atoms"] == expected["atoms"] and item["logic"] == expected["logic"]
    assert item["intent"] == "guarantee"
    for call in trace["calls"][1:]:
        assert all(atom["text"] in call["prompt"] for atom in expected["atoms"])
        assert '"implies"' in call["prompt"] and '"not"' in call["prompt"]
        assert "checked_structure" not in call["prompt"]
    query = next(c["retrieval_requirement"] for c in trace["compiled_context_inputs"] if c["stage"] == "agree_generator")
    assert '"atoms"' not in query and '"logic"' not in query
    assert not list((tmp_path / "agent_artifacts").rglob("requirement_analyst_frontend.json"))


def test_no_implicit_target_in_default_requirement_call(tmp_path, example):
    example["target"] = ""
    example["aadl"] = "system Unrelated\nend Unrelated;\n" + example["aadl"]
    runtime, state = run_ra(tmp_path, example)
    prompt = runtime.calls[0]["prompt"]
    assert example["requirement"] in prompt and example["aadl"] in prompt
    assert "No target supplied." in prompt
    assert state.target_component == ""
    assert state.requirement_analysis["items"][0]["atoms"]


def test_direct_structure_and_retrieval_view_preserve_their_inputs(tmp_path, example):
    runtime, state = run_ra(tmp_path, example)
    generator = AgreeGeneratorAgent(runtime)
    changed = deepcopy(state.requirement_analysis)
    changed["items"][0]["logic"]["op"] = "iff"
    assert generator._format_requirement_analysis(state.requirement_analysis) == generator._format_requirement_analysis(changed)
    view = json.loads(generator._format_requirement_analysis(changed, include_structure=True))
    assert view["items"][0]["logic"] == changed["items"][0]["logic"]
    assert view["items"][0]["atoms"] == changed["items"][0]["atoms"]
    assert generator._format_requirement_analysis(DISABLED, include_structure=True) == DISABLED


def test_temporal_action_text_is_passed_directly_without_type_gate(tmp_path, example):
    requirement = "After the previous two cycles, the controller shall calibrate the unknown probe."
    example["requirement"] = requirement
    response = {"items": [{"id": "R1", "kind": "timing_constraint", "intent": "guarantee",
        "text": requirement, "evidence": [], "atoms": [{"id": "a1", "text": requirement}], "logic": None}]}
    runtime, state = run_ra(tmp_path, example, response)
    AgreeGeneratorAgent(runtime).run(state, False)
    assert state.requirement_analysis["items"][0]["atoms"] == response["items"][0]["atoms"]
    assert requirement in runtime.calls[1]["prompt"] and '"atoms"' in runtime.calls[1]["prompt"]


def test_no_candidates_still_uses_original_text_and_one_ra_call(tmp_path, example):
    example["requirement"] = "Pressure: 41."
    runtime, state = run_ra(tmp_path, example)
    assert example["requirement"] in runtime.calls[0]["prompt"]
    assert '"candidates": []' in runtime.calls[0]["prompt"]
    assert "atoms" in state.requirement_analysis["items"][0]


def test_missing_model_stops_before_llm_call(tmp_path, example):
    runtime = RecordingRuntime(tmp_path, example["simulated_response"])
    runtime.config.requirement_frontend_model = "not_a_local_stanza_model"
    with pytest.raises(FileNotFoundError, match="install_requirement_frontend_models.py"):
        RequirementAnalystAgent(runtime).run(make_state(example), False)
    assert not runtime.calls


def test_unreadable_atoms_report_error_after_one_call(tmp_path, example):
    response = deepcopy(example["simulated_response"])
    response["items"][0]["atoms"] = "not a list"
    runtime = RecordingRuntime(tmp_path, response)
    with pytest.raises(ValueError, match="atoms must be a list"):
        RequirementAnalystAgent(runtime).run(make_state(example), False)
    assert len(runtime.calls) == 1


def test_json_failure_keeps_existing_error_and_original_response(tmp_path, example):
    runtime = RecordingRuntime(tmp_path, "not recoverable JSON")
    state = make_state(example)
    with pytest.raises(ValueError, match="No recoverable JSON object"):
        RequirementAnalystAgent(runtime).run(state, False)
    assert len(runtime.calls) == 1
    assert (state.report_dir(tmp_path) / "requirement_analyst_original_output.txt").read_text(encoding="utf-8") == "not recoverable JSON"


def test_off_does_not_import_frontend_and_keeps_old_call(tmp_path):
    code = """
import builtins, json, pathlib, sys, socket
sys.path.insert(0, str(pathlib.Path('scripts').resolve()))
original = builtins.__import__
def guard(name, *args, **kwargs):
    if name.startswith('stanza') or name.startswith('torch') or name.endswith('requirement_frontend'):
        raise AssertionError('off must not import optional frontend')
    return original(name, *args, **kwargs)
builtins.__import__ = guard
from demo_requirement_hybrid import RecordingRuntime, ROOT, make_state, forbid_network
from agree_autogen.refactor.agents import RequirementAnalystAgent
socket.socket.connect = forbid_network
socket.create_connection = forbid_network
example = json.loads((ROOT / 'tests/fixtures/hybrid_example.json').read_text(encoding='utf-8'))
runtime = RecordingRuntime(pathlib.Path(sys.argv[1]), example['simulated_response'], 'off')
result = RequirementAnalystAgent(runtime).run(make_state(example), False)
assert len(runtime.calls) == 1 and runtime.calls[0]['max_tokens'] == 1200
assert all('atoms' not in item for item in result['items'])
assert 'stanza' not in sys.modules and 'torch' not in sys.modules
"""
    result = subprocess.run([sys.executable, "-B", "-c", code, str(tmp_path)], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_configuration_and_hybrid_output_budget(tmp_path, example, monkeypatch):
    monkeypatch.setenv("AGREE_REQUIREMENT_FRONTEND", "dependency")
    monkeypatch.setenv("AGREE_REQUIREMENT_ANALYST_MAX_TOKENS", "3100")
    config = RuntimeConfig.from_env()
    assert config.requirement_frontend == "dependency" and config.requirement_analyst_max_tokens == 3100
    runtime = RecordingRuntime(tmp_path, example["simulated_response"])
    runtime.config.requirement_analyst_max_tokens = 3100
    RequirementAnalystAgent(runtime).run(make_state(example), False)
    assert runtime.calls[0]["max_tokens"] == 3100
