# def input_parser(inp: str) -> list[int]:
#     inp = inp.strip()
#     int_split_inp = [int(x) for x in inp.split()]
#     return int_split_inp

import re


def solve_1(inp: str) -> int:
    # start_pat = "roygbv"
    inp = inp.replace("\n", "")
    cur_pt = "r"
    dist_mat = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}
    total_dist = 0
    for next_pt in inp:
        next_dist = dist_mat[next_pt] - dist_mat[cur_pt]
        next_dist = 6 + next_dist if next_dist <= 0 else next_dist
        total_dist += next_dist
        cur_pt = next_pt

    return total_dist


def solve_2(inp: str) -> int:
    inp = inp.replace("\n", "")
    new_inp = ""
    for i in "rvbgyo":
        res = re.findall(i, inp)
        new_inp += i * len(res)

    return solve_1(new_inp)


if __name__ == "__main__":
    from advent_of_code_26.utils import get_daily_input

    res = get_daily_input(2)
    inp = res.text
    sol = solve_1(inp)
    print(sol)
    sol = solve_2(inp)
    print(sol)
