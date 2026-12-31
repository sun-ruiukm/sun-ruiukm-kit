import tempfile
from pathlib import Path

from sun_ruiukm_kit.core import SunRuiukmTool


def test_plan_empty_dir():
    with tempfile.TemporaryDirectory() as tmp:
        assert SunRuiukmTool(tmp).plan() == []


def test_category_of_known_and_unknown():
    sorter = SunRuiukmTool(".")
    assert sorter.category_of("a.png") == "images"
    assert sorter.category_of("a.unknown") == "other"


def test_apply_moves_files():
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "note.md").write_text("hi", encoding="utf-8")
        moved = SunRuiukmTool(tmp).apply()
        assert moved == [("note.md", "docs")]
        assert Path(tmp, "docs", "note.md").is_file()
