from seasons import check_birthday
from seasons import get_minutes

def test_check_birthday():
    assert check_birthday("2004-07-07") == ("2004", "07", "07")


