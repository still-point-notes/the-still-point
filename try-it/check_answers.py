# Works out the true answers to the five questions in TRY-IT.md and their
# twins (the limit one smaller), and the even-or-odd check for each. Plain Python 3, no packages. Takes a few seconds.
from math import isqrt

def pairs_product_at_most(x):
    # ordered pairs (a, b) of positive whole numbers with a * b <= x
    r = isqrt(x)
    return 2 * sum(x // a for a in range(1, r + 1)) - r * r

def pairs_squares_at_most(x):
    # ordered pairs (a, b) of positive whole numbers with a^2 + b^2 <= x
    return sum(isqrt(x - a * a) for a in range(1, isqrt(x - 1) + 1))

def squarefree_up_to(n):
    # numbers 1..n with no square factor greater than 1
    sf = bytearray([1]) * (n + 1)
    for k in range(2, isqrt(n) + 1):
        sf[k * k::k * k] = bytearray(len(sf[k * k::k * k]))
    return sum(sf) - 1  # leave out 0

rows = [
    (1, pairs_product_at_most(1063), isqrt(1063)),
    (2, pairs_squares_at_most(2091), isqrt(2091 // 2)),
    (3, pairs_squares_at_most(8031126), isqrt(8031126 // 2)),
    (4, pairs_product_at_most(8531194), isqrt(8531194)),
    (5, squarefree_up_to(1405001), None),
    ("1 twin", pairs_product_at_most(1062), isqrt(1062)),
    ("2 twin", pairs_squares_at_most(2090), isqrt(2090 // 2)),
    ("3 twin", pairs_squares_at_most(8031125), isqrt(8031125 // 2)),
    ("4 twin", pairs_product_at_most(8531193), isqrt(8531193)),
    ("5 twin", squarefree_up_to(1405000), None),
]
for q, answer, diagonal in rows:
    # swapping a and b pairs every answer off, except pairs with a = b,
    # so the count is even or odd as the number of a = b pairs is
    must = "(no simple check)" if diagonal is None else ("even" if diagonal % 2 == 0 else "odd")
    print(f"question {q}: {answer:,}  must be {must}")
