from twttr import shorten

def test_lower_upper_case():
    assert shorten("hello") == "hll"
    assert shorten("HELLO") == "HLL"
    assert shorten("hElLo") == "hlL"

def test_numbers():
    assert shorten("1234") == "1234"

def test_punctuation():
    assert shorten("hello;") == "hll;"


