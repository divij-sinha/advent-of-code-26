def find(key: str, inp: dict[str, str]):
    for inp_key in inp[key]:
        try:
            if "at" in inp_key:
                coords = inp_key.split("at ")[1].split(",")
                return int(coords[0]), int(coords[1])
            elif "from" in inp_key:
                coords_from = find(inp_key.split("from ")[1], inp)
                coords_change = inp_key.split(" ")[0].split(",")
                return coords_from[0] + int(coords_change[0]), coords_from[
                    1
                ] + int(coords_change[1])
            else:
                key_a = inp_key.split("between ")[1].split(" and ")[0]
                key_b = inp_key.split("between ")[1].split(" and ")[1]
                coords_a = find(key_a, inp)
                coords_b = find(key_b, inp)
                return (
                    (coords_a[0] + coords_b[0]) / 2,
                    (coords_a[1] + coords_b[1]) / 2,
                )
        except:
            print(key, inp_key)
            print(inp[key])


def solve_1(links: str) -> int:
    links = [_.strip() for _ in links.strip().splitlines()]
    seen = set()
    for link in links:
        if link.split(" is ")[0] not in seen:
            seen.add(link.split(" is ")[0])
        else:
            print(link.split(" is ")[0])
    inp = {}
    for link in links:
        if inp.get(link.split(" is ")[0]) is None:
            inp[link.split(" is ")[0]] = [link.split(" is ")[1]]
        else:
            inp[link.split(" is ")[0]] = inp[link.split(" is ")[0]].append(
                link.split(" is ")[1]
            )
    return (find("SHOVEL", inp), find("X", inp))


if __name__ == "__main__":
    from advent_of_code_26.utils import get_daily_input

    res = get_daily_input(7)
    inp = res.text
    inp = inp.strip()
    sol = solve_1(inp)
    print(sol)
    # sol = solve_recur(insts, seen=None)
    # print(sol)
