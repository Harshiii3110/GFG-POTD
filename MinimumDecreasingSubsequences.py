
from bisect import bisect_right

class Solution:
    def minDecreasingSub(self, arr: list[int]) -> int:
        tails = []

        for num in arr:
            pos = bisect_right(tails, num)

            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num

        return len(tails)
