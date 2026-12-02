from pathlib import Path
from validation import check_name, is_inside


def test_empty_name(tmp_path):
    assert check_name("", tmp_path / "a.md") != ""


def test_invalid_chars(tmp_path):
    assert check_name("a/b", tmp_path / "a.md") != ""


def test_dot_names(tmp_path):
    assert check_name("..", tmp_path / "x.md") != ""


def test_ok_name(tmp_path):
    assert check_name("idea", tmp_path / "idea.md") == ""


def test_duplicate(tmp_path):
    (tmp_path / "idea.md").write_text("")
    assert check_name("idea", tmp_path / "idea.md") != ""


def test_rename_to_self_allowed(tmp_path):
    f = tmp_path / "idea.md"
    f.write_text("")
    assert check_name("idea", f, ignore=f) == ""


def test_is_inside():
    assert is_inside("/n/A/b.md", "/n/A")
    assert not is_inside("/n/AB/b.md", "/n/A")