import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent.repo_reader import read_text_file, summarize_tree


def test_repo_reader():
    tree = summarize_tree(ROOT)
    assert "src" in tree or "README" in tree
    text = read_text_file(ROOT / "README.md")
    assert len(text) > 0
