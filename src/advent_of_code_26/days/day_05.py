import sys

sys.setrecursionlimit(10000)


append_num = lambda x, y: 10 * x + int(y[1:-1])
mul_num = lambda x, y: x * int(y[2:-1])
div_num = lambda x, y: x // int(y[2:-1])
oct_num = lambda x: int(oct(x)[2:])
bksp_num = lambda x: x // 10


def repl_num(x, y):
    a, b = y[1:-1].split("->")
    return int(str(x).replace(a, b))


def single_solve(start_num: int, inst: str) -> int:
    if "bksp" in inst:
        return bksp_num(start_num)
    elif "oct" in inst:
        return oct_num(start_num)
    elif "*" in inst:
        return mul_num(start_num, inst)
    elif "->" in inst:
        return repl_num(start_num, inst)
    elif "/" in inst:
        return div_num(start_num, inst)
    else:
        return append_num(start_num, inst)


def solve_1(inp: str) -> int:
    inp = inp.strip()
    insts = inp.split()
    total_cnt = 0
    seen = set()
    for i in insts:
        res_1 = single_solve(0, i)
        if res_1 not in seen:
            total_cnt += res_1
            seen.add(res_1)
        for j in insts:
            res_2 = single_solve(res_1, j)
            if res_2 not in seen:
                total_cnt += res_2
                seen.add(res_2)
            for k in insts:
                res_3 = single_solve(res_2, k)
                if res_3 not in seen:
                    total_cnt += res_3
                    seen.add(res_3)

    return total_cnt


def solve_recur(
    inp: str, seen: set | None, start_val: int = 0, total_cnt: int = 0
) -> int:
    inp = inp.strip()
    insts = inp.split()
    total_cnt = 0
    if seen is None:
        seen = set()
    future_res = set()
    for i in insts:
        res_1 = single_solve(start_val, i)
        if res_1 > 9999:
            res_1 = start_val
            continue
        if res_1 in seen:
            continue
        else:
            total_cnt += res_1
            if res_1 not in seen:
                future_res.add(res_1)
            seen.add(res_1)

    for res in future_res:
        total_cnt += solve_recur(
            inp, seen=seen, start_val=res, total_cnt=total_cnt
        )

    return total_cnt


if __name__ == "__main__":
    from advent_of_code_26.utils import get_daily_input

    res = get_daily_input(5)
    inp = res.text
    sol = solve_1(inp)
    print(sol)
    sol = solve_recur(inp=inp, seen=None)
    print(sol)
