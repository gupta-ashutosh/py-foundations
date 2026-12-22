# tests/test_loader.py
import pytest
from loankit.loader import load_applications


def test_loads_a_list(tmp_path):
    f = tmp_path / "apps.json"
    f.write_text('[{"id": "A1"}]', encoding="utf-8")
    assert load_applications(f) == [{"id": "A1"}]


@pytest.mark.parametrize("text", ["{not json", '{"id": "A1"}'])
def test_bad_content_raises_value_error(tmp_path, text):
    f = tmp_path / "apps.json"
    f.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError):
        load_applications(f)


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_applications(tmp_path / "nope.json")