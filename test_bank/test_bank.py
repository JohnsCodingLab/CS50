from bank import value

def test_hello():
    assert value("hello") == 0

def test_word_with_H():
    assert value("Heaven") == 20

def test_word_without_H():
    assert value("love") == 100
