"""Reversible name-only parser view. No types, roles, aliases or logic inferred."""
from dataclasses import dataclass
import re


@dataclass
class RequirementView:
    raw: str
    text: str
    segments: list

    def source(self, start, end):
        if not 0 <= start < end <= len(self.text):
            raise ValueError("invalid_view_span")
        touched = [s for s in self.segments if s["view_span"][0] < end and s["view_span"][1] > start]
        if not touched:
            raise ValueError("unmapped_view_span")
        first, last = touched[0], touched[-1]
        a = first["span"][0] if first["kind"] == "mention" else first["span"][0] + start-first["view_span"][0]
        b = last["span"][1] if last["kind"] == "mention" else last["span"][0] + end-last["view_span"][0]
        return {"text": self.raw[a:b], "span": [a,b],
                "mention_ids": [s["mention_id"] for s in touched if s["kind"] == "mention"]}


def build_view(raw, names=None):
    names = sorted({n for n in (names or ()) if isinstance(n,str) and n and not re.search(r"\s",n)}, key=lambda n:(-len(n),n.lower()))
    pattern = re.compile(r"(?<![\w.])(?:"+"|".join(re.escape(n) for n in names)+r")(?!\w|\.[A-Za-z_])",re.I) if names else None
    spans = [m.span() for m in pattern.finditer(raw)] if pattern else []
    pieces, segments, original, position = [], [], 0, 0
    for index,(start,end) in enumerate(spans):
        if original < start:
            chunk=raw[original:start]
            pieces.append(chunk)
            segments.append({"kind":"copy","text":chunk,"span":[original,start],"view_span":[position,position+len(chunk)]})
            position += len(chunk)
        # Keep ordinary lowercase word names in their natural phrase (e.g.
        # "the chamber pressure"); an inserted article would split the noun phrase.
        replacement = raw[start:end] if re.fullmatch(r"[a-z]+",raw[start:end]) else (
            "signal" if re.search(r"\b(?:the|a|an)\s+$",raw[:start],re.I) else "the signal")
        pieces.append(replacement)
        segments.append({"kind":"mention","mention_id":f"m{index+1}","text":raw[start:end],"span":[start,end],
                         "view_text":replacement,"view_span":[position,position+len(replacement)]})
        position += len(replacement)
        original=end
    if original < len(raw):
        chunk=raw[original:]
        pieces.append(chunk)
        segments.append({"kind":"copy","text":chunk,"span":[original,len(raw)],"view_span":[position,position+len(chunk)]})
    return RequirementView(raw,"".join(pieces),segments)
