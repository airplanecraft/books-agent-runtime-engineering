"""Run fixed responses against a bounded, read-only local tool.
Book: Chapter 3, section 3.1
Run: python run.py 03 demo
"""
from copy import deepcopy
from collections.abc import Callable

from notices import NOTICES, select_source


def fixed_reply(messages: list[dict], scenario: str) -> dict:
    if len(messages) == 1 or scenario == "repeat":
        return {"action": "read_notice", "source_id": "notice-8"}
    record = messages[-1]["content"]
    return dict(action="draft", source_id="notice-99" if scenario == "missing" else "notice-8",
                version=record["version"], text=record["text"])


def citation_matches(proposal: dict, evidence: dict | None) -> bool:
    # region: citation
    if evidence is None:
        return False
    fields = ("source_id", "version", "text")
    return all(proposal[k] == evidence[k] for k in fields)
    # endregion


def run(case: dict, scenario: str = "normal", limit: int = 2,
        reply: Callable = fixed_reply) -> tuple[str, list, dict | None]:
    messages = [{"role": "request", "content": case}]
    events = []
    evidence = None
    for step in range(1, limit + 1):
        proposal = reply(deepcopy(messages), scenario)
        events.append(dict(step=step, proposal=proposal))
        messages.append(dict(role="proposal", content=proposal))
        if not isinstance(proposal, dict):
            return "BAD_SHAPE", events, None
        if proposal.get("action") == "read_notice":
            if set(proposal) != {"action", "source_id"}:
                return "BAD_SHAPE", events, None
            if proposal["source_id"] != "notice-8":
                return "DENIED", events, None
            evidence = select_source(NOTICES, "notice-8", case["recipient_id"], case["business_date"])
            if evidence is None:
                return "NO_SOURCE", events, None
            events[-1]["tool_result"] = evidence
            messages.append(dict(role="tool", content=evidence))
            continue
        if (set(proposal) != {"action", "source_id", "version", "text"}
                or proposal["action"] != "draft" or type(proposal["version"]) is not int
                or not all(isinstance(proposal[key], str) for key in ("source_id", "text"))):
            return "BAD_SHAPE", events, None
        if not citation_matches(proposal, evidence):
            return "UNSUPPORTED", events, None
        return "DRAFT", events, dict(case, source_id=evidence["source_id"], text=proposal["text"], evidence=dict(evidence))
    return "STEP_LIMIT", events, None
