import math
import re


def solve_1(inp: str) -> tuple[int]:
    inp = inp.strip()
    inp_lines = inp.splitlines()

    total_cnt = 0
    for cur_line in inp_lines:
        cur_line = cur_line.strip()
        if cur_line == "?" * len(cur_line):
            total_cnt += 1
        else:
            total_cnt += count_line(cur_line)

    return total_cnt


def solve_2(inp: str) -> tuple[int]:
    new_inp = "".join([_.strip() for _ in inp.strip().splitlines()])
    return count_line(new_inp)


def count_line(inp: str):
    trim_line = trim_seg(inp)
    og_trim_line = trim_line
    for j in range(1, len(trim_line)):
        j_works = True
        trim_line = list(og_trim_line)
        n_pieces = math.ceil(len(trim_line) / j)
        for n in range(1, n_pieces):
            for char_n in range(j):
                if (
                    n * j + char_n >= len(trim_line)
                    or trim_line[char_n] == "?"
                    or trim_line[n * j + char_n] == "?"
                    or trim_line[char_n] == trim_line[n * j + char_n]
                ):
                    if (
                        n * j + char_n < len(trim_line)
                        and trim_line[char_n] == "?"
                    ):
                        trim_line[char_n] = trim_line[n * j + char_n]
                    pass
                else:
                    j_works = False
                    break
            if not j_works:
                break
        if j_works:
            return j

    return len(trim_line)


def trim_seg(inp: str) -> int:
    remove_front = re.sub("^\\?+", "", inp)
    remove_back = re.sub("\\?+$", "", remove_front)
    return remove_back


if __name__ == "__main__":
    from advent_of_code_26.utils import get_daily_input

    res = get_daily_input(4)
    inp = res.text
    sol = solve_1(inp)
    print(sol)
    sol = solve_2(inp)
    print(sol)
