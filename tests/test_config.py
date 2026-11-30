from app.config import load


def test_load() -> None:
    assert load("a: 1") == {"a": 1}
