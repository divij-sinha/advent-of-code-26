NODE_TO_FIND = 2026

COORD_1_X = 47
COORD_1_Y = 30
COORD_2_X = 29
COORD_2_Y = 59
COORD_3_X = 56
COORD_3_Y = 35


def solve_1(links: str) -> int:
    links = [_.strip() for _ in links.strip().split()]
    unrolled_links = []
    for link in links:
        if "," not in link:
            unrolled_links.append(link)
        else:
            f, s = link.split("-")
            for k in s.split(","):
                unrolled_links.append(f"{f}-{k}")

    ring_cnt = 0
    while True:
        ring_cnt += 1
        cnt_dict = {}
        count_2 = []
        count_3 = []
        count_4 = []
        for link in unrolled_links:
            for val in link.split("-"):
                cur_cnt = cnt_dict.get(val, 0) + 1
                cnt_dict[val] = cur_cnt
                if cur_cnt == 2:
                    count_2.append(val)
                elif cur_cnt == 3:
                    count_3.append(val)
                    count_2.remove(val)
                elif cur_cnt == 4:
                    count_4.append(val)
                    count_3.remove(val)

        for fnd_val in ["1", "2", "3", "2026"]:
            if fnd_val in count_2:
                print(f"{fnd_val} in corner in ring :{ring_cnt}")
            elif fnd_val in count_3:
                print(f"{fnd_val} in edge in ring :{ring_cnt}")

        if len(count_4) == 1:
            print(f"total rings {ring_cnt + 1}")
            return int(count_4[0])

        new_unrolled_links = []
        for link in unrolled_links:
            skip_link = False
            for val in link.split("-"):
                if val in count_2 or val in count_3:
                    skip_link = True

            if not skip_link:
                new_unrolled_links.append(link)

        unrolled_links = new_unrolled_links

    return 0


if __name__ == "__main__":
    from advent_of_code_26.utils import get_daily_input

    res = get_daily_input(6)
    inp = res.text
    inp = inp.strip()
    sol = solve_1(inp)
    print(sol)
    # sol = solve_recur(insts, seen=None)
    # print(sol)
