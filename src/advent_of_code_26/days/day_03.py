import numpy as np


def solve(inp: str) -> tuple[int]:
    inplines = [_.strip() for _ in inp.splitlines()]
    n_row = len(inplines)
    n_col = len(inplines[0])
    cur_map = np.zeros((n_row, n_col))
    for i in range(n_row):
        for j in range(n_col):
            if inplines[i][j] == "#":
                cur_map[i, j] = 1
    square_cnt = 0
    rot_square_cnt = 0
    for i in range(n_row):
        for j in range(n_col):
            if cur_map[i, j] == 1:
                for k in range(1, min(n_row - i, n_col - j)):
                    if 4 == np.sum(
                        cur_map[[i, i, i + k, i + k], [j, j + k, j, j + k]]
                    ):
                        square_cnt += 1
                    for l in range(1, n_row):
                        if (
                            i + k + l < n_row
                            and j - l >= 0
                            and 4
                            == np.sum(
                                cur_map[
                                    [i, i + l, i + k, i + k + l],
                                    [j, j + k, j - l, j + k - l],
                                ]
                            )
                        ):
                            rot_square_cnt += 1

    return square_cnt, square_cnt + rot_square_cnt


if __name__ == "__main__":
    from advent_of_code_26.utils import get_daily_input

    res = get_daily_input(3)
    inp = res.text
    sol = solve(inp)
    print(sol)
