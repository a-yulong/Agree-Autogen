"""Offline wiring demonstration: real parser and agents, hand-prepared replies.

No AgentRuntime or API credentials are constructed. A process-wide network guard
is installed before execution. The mock records inputs, not semantic accuracy.
"""
import argparse
import json
import os
from pathlib import Path
import socket
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agree_autogen.refactor.agents import (AgreeGeneratorAgent, RequirementAnalystAgent,
                                          ValidationRepairAgent)
from agree_autogen.refactor.config import RuntimeConfig
from agree_autogen.refactor.prompting import PromptLibrary
from agree_autogen.refactor.state import PipelineState


ANNEX = 'annex agree {** guarantee "synthetic": (pressure > 41 and not latch_locked) => (not ignition_enabled and amber_lamp); **};'


def forbid_network(*args, **kwargs):
    raise AssertionError("Hybrid demonstration must not use the network")


class RecordingRuntime:
    """Only transport/context are simulated; actual agents and readers run."""
    def __init__(self, result_root: Path, response: dict | str, mode: str = "dependency"):
        self.config = RuntimeConfig("", "", "offline-simulated", ROOT, result_root, ROOT / "knowledge_base",
                                    requirement_frontend=mode,
                                    requirement_frontend_model=os.environ.get("AGREE_REQUIREMENT_FRONTEND_MODEL",str(ROOT/"models/requirement_frontend")))
        self.prompts = PromptLibrary(ROOT / "prompts")
        self.response = response
        self.calls = []
        self.contexts = []

    def compiled_agent_context(self, state, stage, rag_enabled, **kwargs):
        self.contexts.append({"stage": stage, "rag_enabled": rag_enabled, **kwargs})
        return {key: "" for key in ("must_follow_rules", "available_symbols", "target_model_context",
                                    "reference_context", "syntax_reference", "pattern_reference", "retrieved_knowledge")}

    def call(self, state, system, prompt, **kwargs):
        self.calls.append({"system": system, "prompt": prompt, **kwargs})
        if kwargs["stage_name"] == "requirement_analyst":
            return self.response if isinstance(self.response, str) else json.dumps(self.response)
        return ANNEX

    def record_recovery(self, state, stage, actions):
        state.recovery_actions.extend(actions)

    def strategy_guidance_enabled(self):
        return False

    def target_model_context(self, state, visible_identifiers, **kwargs):
        return state.raw_aadl


def make_state(example: dict) -> PipelineState:
    return PipelineState("SyntheticHybrid", "", "E3", example["target"], example["requirement"],
                         example["aadl"], references=example["references"])


def demonstrate(output: Path) -> dict:
    example = json.loads((ROOT / "tests/fixtures/hybrid_example.json").read_text(encoding="utf-8"))
    runtime = RecordingRuntime(output / "agent_artifacts", example["simulated_response"])
    state = make_state(example)
    state.requirement_analysis = RequirementAnalystAgent(runtime).run(state, False)
    ra_calls = [c for c in runtime.calls if c["stage_name"] == "requirement_analyst"]
    assert len(ra_calls) == 1
    assert state.requirement_analysis["items"][0]["atoms"] == example["simulated_response"]["items"][0]["atoms"]
    generated = AgreeGeneratorAgent(runtime).run(state, True)
    state.fused_aadl = state.raw_aadl.replace("end SafetyGuard;", generated + "\nend SafetyGuard;")
    repaired = ValidationRepairAgent(runtime).run(state, [], ["synthetic diagnostic"], True)
    interface = RequirementAnalystAgent(runtime)._target_interface_records(state)
    trace = {"scope": "Real local parser and real RA/Generator/Repair methods; ALL LLM replies simulated; no validators or RAG ranking run.",
             "input": example, "interface": interface,
             "analysis": state.requirement_analysis, "calls": runtime.calls, "compiled_context_inputs": runtime.contexts,
             "ra_call_count": len(ra_calls), "generated_simulation": generated, "repair_simulation": repaired}
    output.mkdir(parents=True, exist_ok=True)
    (output / "trace.json").write_text(json.dumps(trace, ensure_ascii=False, indent=2), encoding="utf-8")
    for call in runtime.calls:
        (output / (call["stage_name"] + "_input.txt")).write_text(call["prompt"], encoding="utf-8")
    return trace


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    socket.socket.connect = forbid_network
    socket.create_connection = forbid_network
    trace = demonstrate(args.output)
    print(json.dumps({"ra_calls": trace["ra_call_count"],
                      "atoms": len(trace["analysis"]["items"][0]["atoms"]),
                      "trace": str((args.output / "trace.json").resolve())}, ensure_ascii=False))
