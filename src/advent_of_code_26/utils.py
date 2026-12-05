import os

import dotenv
import httpx

dotenv.load_dotenv()


def get_daily_input(day: int):
    headers = {
        "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:160.0) Gecko/20100101 Firefox/160.0",
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "host": "adventofcode.com",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "en-US,en;q=0.9",
        "cache-control": "no-cache",
        "cookie": os.getenv("COOKIE_STR"),
    }
    url = f"https://adventofcode.com/2026/day/{day}/input"
    print(url)
    res = httpx.get(url, headers=headers)
    print(res)
    return res


if __name__ == "__main__":
    get_daily_input(1)
