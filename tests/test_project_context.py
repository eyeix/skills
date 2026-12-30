"""检查项目上下文的文档约定；实际读写行为由隔离会话演练。"""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "project-context"
SETUP = ROOT / "setup-context"


def read(path):
    return path.read_text(encoding="utf-8")


class ContextContractTests(unittest.TestCase):
    def test_skill_entry_points(self):
        for directory in (CORE, SETUP):
            with self.subTest(skill=directory.name):
                header = read(directory / "SKILL.md").split("---", 2)[1]
                self.assertIn(f"\nname: {directory.name}\n", header)
                manual = "disable-model-invocation: true" in header
                self.assertEqual(manual, directory == SETUP)
                link = f"(./{directory.name}/SKILL.md)"
                self.assertIn(link, read(ROOT / "README.md"))

    def test_spec_template_and_formats(self):
        core = read(CORE / "SKILL.md")
        self.assertIn(".context/tasks/YYMMDD-slug/", core)
        self.assertIn("(spec-template.md)", core)
        for target in re.findall(r"\]\(([^)]+\.md)\)", core):
            self.assertTrue((CORE / target).is_file(), target)
        self.assertIn(".context/adr/", read(CORE / "ADR-FORMAT.md"))
        self.assertIn(".context/issues/", read(CORE / "ISSUE-FORMAT.md"))

    def test_setup_matches_repository_pointer(self):
        setup = read(SETUP / "SKILL.md")
        pointer = setup.split("```markdown\n", 1)[1].split("\n```", 1)[0]
        self.assertTrue(pointer.startswith("## Project Context\n"))
        self.assertEqual(read(ROOT / "AGENTS.md").count(pointer), 1)
        self.assertIn("`spec.md`", pointer)
        self.assertIn("`/setup-context`", pointer)

        self.assertIn("不创建、维护或依赖全局索引", pointer)
        self.assertNotRegex(pointer, r"(?i)\.context/(index|readme|memory|context)\.md")

    def test_global_index_is_not_a_domain_filename_rule(self):
        for directory in (CORE, SETUP):
            with self.subTest(skill=directory.name):
                text = read(directory / "SKILL.md")
                self.assertIn("全局索引", text)
                self.assertIn("`index.md`", text)
                self.assertIn("不分大小写", text)
                self.assertIn("单个任务的地图不属于全局索引", text)
        daily = read(CORE / "SKILL.md")
        self.assertRegex(daily, r"发现全局索引.*`/setup-context`.*不自行改写或删除")

    def test_setup_checks_existing_workspace_before_noop(self):
        setup = read(SETUP / "SKILL.md")
        existing = next(
            line for line in setup.splitlines() if line.startswith("- **只有 `.context/`")
        )
        self.assertIn("检查遗留索引", existing)
        self.assertNotIn("无需改动", existing)
        self.assertRegex(setup, r"无遗留索引.*无需改动")

    def test_index_removal_requires_separate_consent(self):
        setup = read(SETUP / "SKILL.md")
        self.assertIn("确认迁移不等于确认删除索引", setup)
        verify = setup.index("逐项回读目标")
        consent = setup.index("逐项取得用户单独明确确认")
        self.assertLess(verify, consent)
        self.assertIn("不请求删除", setup[verify:consent])
        self.assertIn("未确认或拒绝时保留原文", setup[consent:])
        self.assertIn("不得整文件删除", setup[consent:])

    def test_context_consumers(self):
        legacy = (
            r"\.agentdocs/|agentdocs-setup|\bagent-docs\b|"
            r"\btask\.md\b|\.context/workflow/"
        )
        for entry in ROOT.glob("*/SKILL.md"):
            if entry.parent in (CORE, SETUP):
                continue
            for path in entry.parent.rglob("*.md"):
                with self.subTest(document=path.relative_to(ROOT)):
                    text = read(path)
                    self.assertNotRegex(text, legacy)
                    if ".context/" in text:
                        self.assertIn("`project-context`", text)

    def test_shared_task_paths(self):
        for name in ("code-review", "handoff", "research", "wayfinder"):
            with self.subTest(skill=name):
                self.assertIn(".context/tasks/", read(ROOT / name / "SKILL.md"))
        review = read(ROOT / "code-review/SKILL.md")
        self.assertIn("`spec.md`", review)
        self.assertIn(".context/issues/", review)
