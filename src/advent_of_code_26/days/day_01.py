def input_parser(inp: str) -> list[int]:
    inp = inp.strip()
    int_split_inp = [int(x) for x in inp.split()]
    return int_split_inp


def solve(inp: list[int]) -> tuple[int]:
    cnt = {}
    for i in inp:
        cnt[i] = cnt.get(i, 0) + 1

    sort_cnt = sorted(cnt, key=cnt.get, reverse=True)
    return (
        sort_cnt[0] * sort_cnt[1] * sort_cnt[2],
        sort_cnt[-1] * sort_cnt[-2] * sort_cnt[-3],
    )


if __name__ == "__main__":
    from advent_of_code_26.utils import get_daily_input

    res = get_daily_input(1)
    inp = res.text
    parsed_inp = input_parser(inp)
    sol = solve(parsed_inp)
    print(sol)
