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
    sol = day_01.solve(parsed_test_inp)
    assert sol[0] == 186276
    assert sol[1] == 193050


def test_day_2():
    from .days import day_02

    assert day_02.solve_1("obbvb") == 16
    assert day_02.solve_1("roygbv") == 11
    assert day_02.solve_1("vbgyor") == 30
    assert day_02.solve_1("vvvvvv") == 35

    assert day_02.solve_2("vrvbvg") == 33
    assert day_02.solve_2("groovyyoyo") == 55
    assert day_02.solve_2("roygbvroygbvroygbv") == 103


def test_day_3():
    from .days import day_03

    assert (
        day_03.solve("""#...#
                          .....
                          .....
                          .....
                          #...#""")[0]
        == 1
    )
    assert (
        day_03.solve(""".#...
....#
.....
#....
...#.
""")[1]
        == 1
    )
    assert (
        day_03.solve("""..#..
.....
#...#
.....
..#..
""")[1]
        == 1
    )

    assert (
        day_03.solve("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""")[1]
        == 6
    )

    assert (
        day_03.solve("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""")[1]
        == 6
    )

    assert (
        day_03.solve("""#.###
.##.#
##.##
.#.#.
.##.#
""")[1]
        == 5
    )

    assert (
        day_03.solve("""#######
#######
#######
#######
#######
#######
#######""")[1]
        == 196
    )


def test_day_4():
    from .days import day_04

    assert day_04.solve_1("???") == 1
    assert day_04.solve_1("??b?????") == 1
    assert day_04.solve_1("?rv") == 2
    assert day_04.solve_1("rgbrgbrgbr") == 3
    assert day_04.solve_1("??bg?v??") == 4
    assert day_04.solve_1("o??v???y") == 5
    assert day_04.solve_1("?oob?v") == 5


def test_day_5():
    from .days import day_05

    assert day_05.single_solve(0, "[9]") == 9
    assert day_05.single_solve(9, "[/2]") == 4
    assert day_05.single_solve(123, "[oct]") == 173

    full_inst = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    assert day_05.solve_1(full_inst.split()) == 4268
    assert day_05.solve_recur(["[*2]"], start_val=1, seen=None) == 16382
    assert day_05.solve_recur(full_inst.strip().split(), seen=None) == 35332647


def test_day_6():
    from .days import day_06

    inp = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

    assert day_06.solve_1(inp) == 6


def test_day_7():
    from .days import day_07

    inp = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

    assert day_07.solve_1(inp) == (10185, 13797)
