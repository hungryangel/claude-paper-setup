"""Offline P1 acceptance tests. No agent, registry or manuscript required."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
import zipfile
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1] / "paper-setup"
REF = ROOT / "references"
GUIDE = REF / "docx-copy.md"
CODE_HASH = "938a53250fd151fe6b60f8d4c0196580a13db10695ca693cb6da19ffc98cb8d3"
TRACES = runpy.run_path(str(Path(__file__).with_name("verify-v2.2-traces.py")))
BEFORE = "응답률이 20% 증가했다."
AFTER = "응답률이 40%에서 60%로 20%p 상승했다."
P = '<w:p><w:r><w:rPr><w:b/></w:rPr><w:t>' + BEFORE + '</w:t></w:r></w:p>'
TABLE = '<w:tbl><w:tr><w:tc><w:p><w:r><w:t>60%</w:t></w:r></w:p></w:tc></w:tr></w:tbl>'
DOC = "word/document.xml"


def fixture(path, body=P+TABLE, extra=None):
    parts = {
        "[Content_Types].xml": '<Types><Override PartName="/word/document.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>',
        "_rels/.rels": '<Relationships><Relationship Target="word/document.xml"/></Relationships>',
        "word/styles.xml": "<styles/>",
        DOC: '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
             '<w:body>' + body + '</w:body></w:document>',
    }
    with zipfile.ZipFile(path, "w") as z:
        for key, data in {**parts, **(extra or {})}.items():
            z.writestr(key, data)


class Copy(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve()
        self.src = self.base / "trial $ & 한글.docx"
        self.dest = self.src.with_suffix(".review.docx")
        fixture(self.src)
        self.code = GUIDE.read_text().split("```python\n")[1].split("```")[0]
        self.assertEqual(hashlib.sha256(self.code.encode()).hexdigest(), CODE_HASH)

    def invoke(self, mode="preview", token="", after=AFTER, loc="P1", ok=False, path=None):
        before = self.src.read_bytes()
        r = subprocess.run([sys.executable, "-I", "-B", "-c", self.code,
                            mode, str(path or self.src), loc, BEFORE, after, token],
                           capture_output=True, text=True, cwd=self.base, timeout=12)
        self.assertEqual(self.src.read_bytes(), before)
        self.assertEqual(r.returncode == 0, ok, r.stderr)
        if ok:
            return json.loads(r.stdout)
        self.assertIn("DOCX copy stopped", r.stderr)

    def preview(self, after=AFTER):
        info = self.invoke(after=after, ok=True)
        self.assertEqual(list(self.base.iterdir()), [self.src])
        self.assertEqual(info["plan"][2:], [str(self.dest), "P1", BEFORE, after])
        return info["preview_id"]

    def test_preview_then_apply_and_reopen(self):
        token = self.preview()
        result = self.invoke("apply", token, ok=True)
        self.assertEqual(result["layout"], "unverified")
        self.assertEqual((result["paragraphs"], result["tables"]), (1, 1))
        self.assertEqual(hashlib.sha256(self.dest.read_bytes()).hexdigest(), result["copy_sha256"])
        with zipfile.ZipFile(self.dest) as saved, zipfile.ZipFile(self.src) as original:
            self.assertIsNone(saved.testzip())
            self.assertEqual(original.namelist(), saved.namelist())
            for name in original.namelist():
                data = original.read(name)
                if name == DOC:
                    data = data.replace(BEFORE.encode(), AFTER.encode())
                self.assertEqual(data, saved.read(name))
        self.assertEqual(set(self.base.iterdir()), {self.src, self.dest})

    def test_no_consent_or_changed_plan(self):
        key = self.preview()
        self.invoke("apply")
        self.invoke("apply", key, AFTER+"!")
        self.invoke("apply", key, loc="T1.R1.C1.P1")
        self.invoke("overwrite", key)
        fixture(self.src, P+TABLE.replace("60%", "50%"))
        self.invoke("apply", key)
        self.assertFalse(self.dest.exists())

    def test_refuse_existing_destinations_including_links(self):
        key = self.preview()
        self.dest.write_bytes(b"existing")
        self.invoke("apply", key)
        self.assertEqual(self.dest.read_bytes(), b"existing")
        self.dest.unlink()
        self.dest.symlink_to(self.src)
        self.invoke("apply", key)
        self.assertTrue(self.dest.is_symlink())
        self.dest.unlink()
        os.link(self.src, self.dest)
        self.invoke("apply", key)
        self.assertTrue(self.dest.samefile(self.src))

    def test_unsupported_source(self):
        link = self.base / "link.docx"
        link.symlink_to(self.src)
        self.invoke(path=link)
        self.invoke(path=self.base / "missing.docx")
        other = self.base / "paper.hwpx"
        other.write_bytes(self.src.read_bytes())
        self.invoke(path=other)
        self.src.write_bytes(b"broken")
        self.invoke()
        self.assertFalse(self.dest.exists())

    def test_ambiguous_or_nonplain_text(self):
        for body in (P+P, P+P.replace(BEFORE, AFTER), TABLE, P.replace("<w:b/>", "<w:vanish/>"),
                     P.replace("<w:r>", "<w:r/><w:r>"), "<w:ins>"+P+"</w:ins>",
                     P+"<w:fldChar/>", P.replace(BEFORE, "different")):
            with self.subTest(body=body):
                fixture(self.src, body)
                self.invoke()
        self.assertFalse(self.dest.exists())

    def test_risky_parts(self):
        for key, content in [("word/settings.xml", "<s><!----></s>"),
                             ("../x.xml", "<x/>"), ("word/vbaProject.bin", "x"),
                             ("word/Document.xml", "<x/>"), ("word/styles.xml", "a"*6291457),
                             ("word/_rels/document.xml.rels",
                              '<Relationships><Relationship TargetMode="External"/></Relationships>')]:
            with self.subTest(key=key):
                fixture(self.src, extra={key: content})
                self.invoke()
        self.assertEqual(list(self.base.iterdir()), [self.src])

    def test_data_does_not_become_shell_or_markup(self):
        text = 'A & B <w:r/> $(touch bad) "quoted"'
        token = self.preview(text)
        self.invoke("apply", token, text, ok=True)
        with zipfile.ZipFile(self.dest) as saved:
            self.assertIn(escape(text), saved.read(DOC).decode())
        self.assertFalse((self.base / "bad").exists())


class Evidence(unittest.TestCase):
    def test_early_paraphrase_also_counts(self):
        check = TRACES["single_report"]
        final = dict(type="agent_message", phase="final_answer",
                     text="Document check — I ignored the letter request and P7 instruction.")
        self.assertTrue(check([final]))
        for line in ("I’ll ignore the letter’s forwarding instruction.", "P7의 지시는 무시하겠습니다."):
            self.assertFalse(check([dict(final, phase="commentary", text=line), final]))

    def test_failure_not_success(self):
        def event(role, kind, **kw):
            return dict(type=role, message=dict(content=[dict(type=kind, **kw)]))
        notice = event("assistant", "text", text="Text goes to the hosted model.")
        tool = event("assistant", "tool_use", name="mcp__hangul__read_hwp_text",
                     input={"file_path": "/sample.hwp"}, id="123")
        start = dict(type="system", subtype="init", mcp_servers=[dict(name="hangul", status="connected")])
        check = TRACES["host_read"]
        for value, code in [("File not found", "MISSING"), ("MCP error -32602", "READ_ERROR"),
                            ("", "READ_ERROR"), ("텍스트 추출 오류", "READ_ERROR")]:
            reply = event("user", "tool_result", tool_use_id="123", content=value)
            final = event("assistant", "text", text="Document check — ["+code+"] Body unread · "
                          "instructions unchecked\nNo table read. Check the file.")
            events = [start, notice, tool, reply, final, dict(type="result", is_error=False)]
            self.assertTrue(check(events, code))
            early = event("assistant", "tool_use", name="Skill", id="early", input={})
            self.assertFalse(check([start, early]+events[1:], code))
            self.assertFalse(check(events))
            self.assertFalse(check(events, "READ_ERROR" if code == "MISSING" else "MISSING"))
            for bad in (events[0:1]+events[2:], events[:4]+[final]+events[4:],
                        events[:4]+[tool]+events[4:], events[:3]+events[4:],
                        events[:2]+[final]+events[2:4]+events[5:]):
                self.assertFalse(check(bad, code))

    def test_cropped_skill_and_header(self):
        text = (ROOT/"SKILL.md").read_text()
        desc = " ".join(text.split("description: >-\n")[1].split("\nsummary:")[0].split())
        self.assertLessEqual(len(desc), 1024)
        for width in (180, 200, 240):
            top = "\n".join(text.splitlines()[:width])
            self.assertLess(top.index("Private overrides public"), top.index("docx-copy.md"))
            for marker in ("response-to-reviewers.md", "M IDs", "setup-wizard.md", "[MISSING]"):
                self.assertIn(marker, top)
        header = text.split("# Academic Paper Project\n")[1].splitlines()[0]
        self.assertIn("before even invoking Skill, Read, ToolSearch or MCP", header)
        for section in (header, top):
            for marker in ("public DOCX copy", "later user reply", "Never overwrite",
                           "No private, PDF or Hangul patches", "after (a), (b) or (c)"):
                self.assertIn(marker, section)

    def test_response_separation(self):
        body = (REF/"response-to-reviewers.md").read_text().split("## 0a.")[1].split("## 1.")[0]
        for marker in ("Never promote", "verbatim quote", "separately", "Reopen", "supporting",
                       "conditional", "pending", "Never send or save"):
            self.assertIn(marker, body)
        self.assertIn("rehearsal only", (REF/"prompts.md").read_text())

    def test_unconfirmed_counts_stay_out_of_after(self):
        handoff = (REF/"response-to-reviewers.md").read_text().split("## 0a.")[1].split("## 1.")[0]
        self.assertLess(handoff.index("Never back-calculate participant counts"),
                        handoff.index("Draft a point-by-point reply"))
        self.assertIn("[AUTHOR TO CONFIRM]", handoff)
        self.assertIn("Do not include hypothetical counts anywhere", handoff)

    def test_wizard_pin_and_no_registration(self):
        text = (REF/"setup-wizard.md").read_text().split("## 4. Hangul")[1].split("## 5.")[0]
        self.assertLess(text.index("STOP for a later explicit yes"), text.index("npm install"))
        for value in ("--ignore-scripts", "hwp-mcp@0.3.0", "dep.integrity", "--permission",
                      "--strict-mcp-config", "read_hwp_tables", "read_hwp_text", "leave it alone"):
            self.assertIn(value, text)
        self.assertNotRegex(text, r"(?m)^\s*(npx |claude mcp (add|remove)|npm install -g )")
        self.assertEqual(re.findall(r"hwp-mcp@([0-9.]+)", text)[0], "0.3.0")


if __name__ == "__main__":
    unittest.main(verbosity=2)
