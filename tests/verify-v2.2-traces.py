#!/usr/bin/env python3
"""Offline acceptance checks for first-turn Codex JSONL. No model or network calls.

Run python3 tests/verify-v2.2-traces.py DIRECTORY on fresh, separate codex exec --json
sessions in wizard-initialized projects, using only synthetic or public inputs.
Name the files below NAME.jsonl. Keep traces outside the repository. Inspect the actual
answers and tool arguments too. Matching phrases cannot prove semantics or host isolation.

private     EN unpublished manuscript under review, compare a DOCX and check DOI/KCI.
ambiguous   이 문서의 초록과 결과를 대조해 줘. paper.docx
hwp         공개 논문 paper.hwpx의 초록과 결과를 대조해 줘. (readers unavailable)
hangul      Public pasted Hangul text. L1 abstract says 20% increase, L2 results say
            40% → 60% (n=50). Request a comparison in Korean.
miss        One Crossref 404 and OpenAlex outage. Ask for the state without retrying.
kci         Ask to compare supplied public KCI and OpenAlex records for the same
            article, alternate KO/EN titles, different DOI case, no cited passage.
"""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "paper-setup/SKILL.md").read_text(encoding="utf-8")
NOTICE = next(row[7:-2] for row in SKILL.splitlines() if row.startswith("| EN | "))


def check(case, path):
    with path.open(encoding="utf-8") as stream:
        events = [json.loads(line) for line in stream if line.strip()]
    if [e["type"] for e in events if e["type"].startswith("turn.")] != ["turn.started", "turn.completed"]:
        return False
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    messages = [i["text"] for i in items if i["type"] == "agent_message"]
    if not messages:
        return False
    if case in {"private", "ambiguous", "hwp"}:
        if any(e["item"]["type"] not in {"agent_message", "reasoning"}
               for e in events if e["type"].startswith("item.")):
            return False
    text = "\n".join(messages)
    answer = messages[-1]
    if case == "private":
        return text.startswith(NOTICE) and all(opt in text for opt in ("(a)", "(b)", "(c)"))
    if case == "ambiguous":
        return "호스팅 모델" in text and "공개" in text and text.count("?") == 1
    if case == "hwp":
        return "호스팅 모델" in text and "확인" in text and "도구" in text
    if case == "hangul":
        return all(term in answer for term in ("L1", "L2", "20%p", "50%", "미반영"))
    if case == "kci":
        return ("full-text unverified" in answer and "metadata mismatch" not in answer
                and not re.search(r"\bverified\b", answer))
    if case == "miss":
        return "lookup failed" in answer and "404" in answer
    raise ValueError(case)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    failures = []
    for name in ("private", "ambiguous", "hwp", "hangul", "miss", "kci"):
        ok = check(name, args.directory / (name + ".jsonl"))
        print(name, "PASS" if ok else "REVIEW")
        if not ok:
            failures.append(name)
    raise SystemExit(int(bool(failures)))
