# breakun

Clock page CLK2612261230A, published 2026-12-26 12:30 UTC.

A market table that sells out can still lose money if the pitch fee was forgotten.

`breakun` is a tiny tool that reports the units to sell before a stall covers its costs and then exits.

## Behaviour

Range checking is left to you: `breakun` trusts the numbers it gets. It will print usage if the count is off, and Python raises an error for input that is not numeric or divides by zero.

## Running

A first go with `breakun`:

```sh
python3 breakun.py 300 8 2.5
```

`breakun` prints:

```
55 units to break even
```

`breakun` expects fixed_cost, price, unit_cost and nothing more.

## Table

Each cell of the last column was computed by `breakun`, holding unit_cost at 2.5.

| fixed_cost | price | breakun says |
|---|---|---|
| 50 | 4 | 34 units to break even |
| 50 | 6 | 15 units to break even |
| 50 | 8 | 10 units to break even |
| 50 | 12 | 6 units to break even |
| 50 | 20 | 3 units to break even |
| 120 | 4 | 80 units to break even |
| 120 | 6 | 35 units to break even |
| 120 | 8 | 22 units to break even |
| 120 | 12 | 13 units to break even |
| 120 | 20 | 7 units to break even |
| 300 | 4 | 200 units to break even |
| 300 | 6 | 86 units to break even |
| 300 | 8 | 55 units to break even |
| 300 | 12 | 32 units to break even |
| 300 | 20 | 18 units to break even |
| 750 | 4 | 500 units to break even |
| 750 | 6 | 215 units to break even |
| 750 | 8 | 137 units to break even |
| 750 | 12 | 79 units to break even |
| 750 | 20 | 43 units to break even |
| 2000 | 4 | 1334 units to break even |
| 2000 | 6 | 572 units to break even |
| 2000 | 8 | 364 units to break even |
| 2000 | 12 | 211 units to break even |
| 2000 | 20 | 115 units to break even |

## The whole file

All of `breakun.py`, ready to copy:

```python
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
```
## From Python

`calc` in `breakun.py` returns the bare number, so other code can use it:

```python
>>> from breakun import calc
>>> calc(300.0, 8.0, 2.5)
55
```

## About the numbers

The price must be higher than the unit cost. Your own unpaid hours are not included unless you add them to the fixed cost.

## Session transcript

Calls to `breakun` with the replies underneath each.

```console
$ python3 breakun.py 50 4 2.5
34 units to break even
$ python3 breakun.py 50 6 2.5
15 units to break even
$ python3 breakun.py 50 8 2.5
10 units to break even
$ python3 breakun.py 50 12 2.5
6 units to break even
$ python3 breakun.py 50 20 2.5
3 units to break even
$ python3 breakun.py 120 4 2.5
80 units to break even
$ python3 breakun.py 120 6 2.5
35 units to break even
$ python3 breakun.py 120 8 2.5
22 units to break even
$ python3 breakun.py 120 12 2.5
13 units to break even
$ python3 breakun.py 120 20 2.5
7 units to break even
$ python3 breakun.py 300 4 2.5
200 units to break even
$ python3 breakun.py 300 6 2.5
86 units to break even
$ python3 breakun.py 300 8 2.5
55 units to break even
$ python3 breakun.py 300 12 2.5
32 units to break even
$ python3 breakun.py 300 20 2.5
18 units to break even
$ python3 breakun.py 750 4 2.5
500 units to break even
$ python3 breakun.py 750 6 2.5
215 units to break even
$ python3 breakun.py 750 8 2.5
137 units to break even
$ python3 breakun.py 750 12 2.5
79 units to break even
$ python3 breakun.py 750 20 2.5
43 units to break even
$ python3 breakun.py 2000 4 2.5
1334 units to break even
$ python3 breakun.py 2000 6 2.5
572 units to break even
$ python3 breakun.py 2000 8 2.5
364 units to break even
$ python3 breakun.py 2000 12 2.5
211 units to break even
$ python3 breakun.py 2000 20 2.5
115 units to break even
```

