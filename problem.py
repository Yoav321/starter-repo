"""
Explain your program
Yoav Bierkatz - December 2026
"""


def main() -> None:
  case_count: int = int(input())
  for _ in range(case_count):
    h: int = 0
    m: int = 0
    s: int = 0
    time: str = input()
    where_h = time.find("h")
    if where_h == -1:
      h: int = 00
    else:
      h: int = int(time[where_h - 1])
      if time[where_h - 2].isdigit() and where_h >= 2:
        h: int = int(time[where_h - 2]) * 10
        h += int(time[where_h - 1])

    where_m = time.find("m")
    if where_m == -1:
      m: int = 00
    else:
      m: int = int(time[where_m - 1])
      if time[where_m - 2].isdigit() and where_m >= 2:
        m: int = int(time[where_m - 2]) * 10
        m += int(time[where_m - 1])

    where_s = time.find("s")
    if where_s == -1:
      s: int = 00
    else:
      s: int = int(time[where_s - 1])
      if time[where_s - 2].isdigit() and where_s >= 2:
        s: int = int(time[where_s - 2]) * 10
        s += int(time[where_s - 1])

  print(f"{h:02d}:{m:02d}:{s:02d}")



if __name__ == "__main__":
  main()
