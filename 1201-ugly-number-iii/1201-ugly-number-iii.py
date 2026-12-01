from math import lcm
from bisect import bisect_left

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, bc, ac, abc = lcm(a, b), lcm(b, c), lcm(a, c), lcm(a, b, c)
        count = lambda x: x//a + x//b + x//c - x//ab - x//bc - x//ac + x//abc
        return bisect_left(range(2 * 10**9 + 1), n, key=count)