"""Exercise the real orchestrator without an API, embedding model, or external validators."""
import pytest

from agree_autogen import case_runner
from agree_autogen.refactor import agents
from agree_autogen.refactor.config import RuntimeConfig
from agree_autogen.refactor.orchestrator import RefactoredAgreeAutogenPipeline
from agree_autogen.refactor.state import ValidationOutcome


MODEL = """package Demo
public
system Unrelated
end Unrelated;
process GF_Monitor
features
    gfRequested: out data port Base_Types::Boolean;
end GF_Monitor;
process implementation
    GF_Monitor.GF_Monitor_impl
end GF_Monitor.GF_Monitor_impl;
end Demo;
"""
REQUIREMENT = "The GF_Monitor component shall request geofence protection."
TARGET = "GF_Monitor.GF_Monitor_impl"
ANNEX = 'annex agree {** guarantee "request": gfRequested; **};'


@pytest.mark.parametrize("setting,analysts", [
    ("E1", []),
    ("E2", ["requirement_analyst", "model_analyst"]),
    ("E3", ["requirement_analyst", "model_analyst"]),
    ("E4", ["requirement_analyst", "model_analyst"]),
    ("E5", ["requirement_analyst"]),
    ("E6", ["model_analyst"]),
    ("E7", []),
])
def test_stages_and_target_resolution(tmp_path, monkeypatch, setting, analysts):
    config = RuntimeConfig("", "offline", "mock", tmp_path, tmp_path / "output",
                           tmp_path / "knowledge", requirement_frontend="off")
    pipeline = RefactoredAgreeAutogenPipeline(config)
    monkeypatch.setenv("AGREE_AGENT_STRATEGY_GUIDANCE", "1")
    monkeypatch.setenv("AGREE_TARGET_CONTEXT_MODE", "focused")
    monkeypatch.setattr(pipeline.runtime, "rag_context", lambda *a, **kw: "")
    calls = []

    def resolve(requirement, aadl):
        calls.append("match")
        assert requirement == REQUIREMENT
        return case_runner.extract_target_component(requirement, aadl)

    def reply(state, system, prompt, *, stage_name, **kwargs):
        calls.append(stage_name)
        if stage_name == "requirement_analyst":
            assert not state.target_component
            assert MODEL in prompt and REQUIREMENT in prompt
            assert "No target supplied." in prompt
            return '{"items": []}'
        assert state.target_component == TARGET
        if stage_name == "model_analyst":
            assert "process GF_Monitor" in prompt
            assert "system Unrelated" not in prompt
            return '{"component_types": [{"name": "GF_Monitor"}]}'
        if stage_name == "model_fusion_target":
            assert REQUIREMENT in prompt and TARGET in prompt
            return '{"mentioned_component_type": "GF_Monitor", "evidence": "GF_Monitor"}'
        if stage_name == "model_fusion_plan":
            return '{"target_component_type": "GF_Monitor"}'
        if stage_name == "agree_generator":
            return ANNEX
        assert stage_name == "bare_direct"
        return MODEL

    def validate(state, artifact):
        calls.append("validate")
        if setting != "E1":
            assert state.fused_aadl.count("annex agree") == 1
            assert state.fused_aadl.index("annex agree") < state.fused_aadl.index("end GF_Monitor;")
        return ValidationOutcome(aadl_executed=True, agree_executed=True,
                                 raw={"artifact_path": str(artifact)})

    monkeypatch.setattr(agents, "extract_target_component", resolve)
    monkeypatch.setattr(pipeline.runtime, "call", reply)
    monkeypatch.setattr(pipeline.validator, "validate", validate)
    result = pipeline.run_case(setting, "001", "", MODEL, REQUIREMENT, "", [])
    assert result["success"], result.get("stage_error")
    assert result["target_component"] == TARGET
    expected = ["requirement_analyst"] if "requirement_analyst" in analysts else []
    expected.append("match")
    if "model_analyst" in analysts:
        expected.append("model_analyst")
    if setting == "E1":
        expected += ["bare_direct", "validate"]
    else:
        expected += ["agree_generator", "model_fusion_target", "model_fusion_plan", "validate", "validate"]
    assert calls == expected


def test_wrapped_implementation_and_aliases():
    names = case_runner._collect_declared_component_names(MODEL)
    assert names == ["Unrelated", "GF_Monitor", TARGET]
    assert case_runner._find_declared_name_in_requirement("gf_monitor_impl shall respond", names) == TARGET
    assert case_runner._find_declared_name_in_requirement("Check the impl", names) is None
    assert case_runner.extract_target_component("Request geofence protection.", MODEL) == TARGET


def test_spelled_target_wins_over_incidental_aliases():
    match = case_runner._find_declared_name_in_requirement
    assert match("The Producer_Th component has a bound.", ["Producer_Th", "A.Impl"]) == "Producer_Th"
    assert match("TCAS.impl routes to surveillance.port", ["TCAS.impl", "Surveillance.impl"]) == "TCAS.impl"
    assert match("Keep a bound.", ["A.Impl"]) is None
    # Implementation suffixes need not be spelled "impl".
    assert match("Route from temp_control.i to voter.port", ["voter.impl", "temp_control.i"]) == "temp_control.i"
    assert match("Use Board.RTOS", ["Board.impl", "Board.RTOS"]) == "Board.RTOS"


def test_case_loader_defers_automatic_target_selection(tmp_path, monkeypatch):
    case = tmp_path / "Case001"
    case.mkdir()
    (case / "Case001_Base.txt").write_text(MODEL, encoding="utf-8")
    (case / "Case001_Req.txt").write_text(REQUIREMENT, encoding="utf-8")
    monkeypatch.setenv("AGREE_SOURCE_ROOT", str(tmp_path))
    monkeypatch.setattr(case_runner, "collect_aadl_models", lambda path: {"references": []})

    class Pipeline:
        def run_case(self, **kwargs):
            assert kwargs["target_component"] == ""
            assert kwargs["requirement_text"] == REQUIREMENT
            return {"target_component": TARGET}

    result = case_runner.run_single_case(Pipeline(), 1, "")
    assert result["target_component"] == TARGET


def test_repair_references_only_use_current_retrieval(tmp_path, monkeypatch):
    config = RuntimeConfig("", "offline", "mock", tmp_path, tmp_path / "output",
                           tmp_path / "knowledge", requirement_frontend="off")
    runtime = RefactoredAgreeAutogenPipeline(config).runtime
    state = agents.PipelineState("001", "", "E2", TARGET, REQUIREMENT, MODEL)
    monkeypatch.setenv("AGREE_RAG_DIGEST", "0")
    monkeypatch.setenv("AGREE_RAG_ENHANCED", "1")
    monkeypatch.setenv("AGREE_AGENT_CARD_GUIDANCE", "1")
    cards = "<KSYN_CARDS>\n[KSYN-1]\nTopic: input_rule\nUse input_rule here.\n</KSYN_CARDS>"
    monkeypatch.setattr(runtime.rag, "build_enhanced", lambda **kw: {
        "context": cards if kw["enabled"] else "RAG_DISABLED", "metadata": {}, "debug": {}
    })
    first = runtime.compiled_agent_context(state, "validation_repair", True)
    assert "input_rule" in first["syntax_reference"]
    state.setting = "E3"
    second = runtime.compiled_agent_context(state, "validation_repair", False)
    assert not second["syntax_reference"] and not second["pattern_reference"]
    assert not state.retrieval_context
