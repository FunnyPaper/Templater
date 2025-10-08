from templater.greet import greet


def test_greet():
    assert greet('LAM') == 'Hello LAM'