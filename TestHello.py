from hello import hello ,good_bye

def test_hello():
    assert hello() == "hi"


def test_good_bye():
    assert good_bye() == "good_bye"