import pytest

from uriv import is_valid_uri, parse_uri


def test_is_valid_uri_basic():
    assert is_valid_uri("https://example.com/path?x=1#frag")


def test_is_valid_uri_invalid():
    assert not is_valid_uri("")
    assert not is_valid_uri("ht!tp://x")


def test_parse_uri_components():
    uri = "https://user:pass@example.com:8080/path?x=1#frag"
    data = parse_uri(uri)

    assert data["scheme"] == "https"
    assert data["hostname"] == "example.com"
    assert data["port"] == 8080
    assert data["path"] == "/path"
    assert data["query"] == "x=1"
    assert data["fragment"] == "frag"


def test_parse_uri_type_error():
    with pytest.raises(TypeError):
        parse_uri(123)
