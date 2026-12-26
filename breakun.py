#!/usr/bin/env python3
"""breakun: units to sell before a stall covers its costs."""
import sys
from math import ceil


def calc(fixed_cost, price, unit_cost):
    """breakun takes fixed_cost, price, unit_cost."""
    return ceil(fixed_cost/(price-unit_cost))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: breakun.py fixed_cost price unit_cost")
    breakun_in = [float(x) for x in sys.argv[1:]]
    print(calc(*breakun_in), "units to break even")
