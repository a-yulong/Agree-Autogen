"""Checks for the published knowledge files. No embedding model or LLM is needed."""
import json
from pathlib import Path

import pytest

from agree_autogen.refactor.rag_bundle import RagBundleBuilder


ROOT = Path(__file__).resolve().parents[1] / "knowledge_base"


def test_retrieval_sources():
    kb = RagBundleBuilder(ROOT)
    path = ROOT / "processed/ksyn/syntax_rules.jsonl"
    rules = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    assert len(rules) == len({r["id"] for r in rules}) == 35
    assert all(r["source"] and r["category"] for r in rules)
    assert [(r["id"], r["title"], r["description"]) for r in rules] == [
        (card.card_id, card.topic, card.body) for card in kb.cards["Ksyn"]
    ]
    assert {k: len(v) for k, v in kb.cards.items()} == {"Ksyn": 35, "Kexp": 18, "Kdef": 38}
    source = ROOT / "processed/kdef/defensive_rules.jsonl"
    rules = [json.loads(line) for line in source.read_text(encoding="utf-8").splitlines()]
    assert len(rules) == len({r["id"] for r in rules}) == 34
    assert [(r["id"], r["title"]) for r in rules] == [
        (card.card_id, card.topic) for card in kb.cards["Kdef"][-34:]
    ]


def test_multiline_package_boundaries():
    kb = RagBundleBuilder(ROOT)
    text = (ROOT / "processed/kexp/agree_code_knowledge_dataset.txt").read_text(encoding="utf-8")
    packages = kb._split_kexp_packages(text)
    assert len(packages) == 12
    assert len({package.split()[1] for package in packages}) == len(packages)
    for package, card in zip(packages, kb.cards["Kexp"]):
        assert package.endswith("end " + package.split()[1] + ";")
        assert " ".join(package.split()) == card.body


def test_markdown_fallback_and_duplicate_id(tmp_path):
    folder = tmp_path / "processed/ksyn"
    folder.mkdir(parents=True)
    (folder / "notes.md").write_text("Legacy note", encoding="utf-8")
    assert RagBundleBuilder(tmp_path).cards["Ksyn"][0].body == "Legacy note"
    line = json.dumps(dict(id="syntax.a", category="types", title="A", description="Rule"))
    path = folder / "syntax_rules.jsonl"
    path.write_text(line, encoding="utf-8")
    assert [item.body for item in RagBundleBuilder(tmp_path).cards["Ksyn"]] == ["Rule"]
    path.write_text(line + "\n" + line, encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate id"):
        RagBundleBuilder(tmp_path)
