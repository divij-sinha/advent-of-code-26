from .utils import get_daily_input


def test_input_fetch():
    res = get_daily_input(1)
    assert res.status_code == 200


def test_day_1():
    from .days import day_01

    test_inp = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
    parsed_test_inp = day_01.input_parser(test_inp)
    sol = day_01.solve_1(parsed_test_inp)
    assert sol[0] == 186276
    assert sol[1] == 193050
