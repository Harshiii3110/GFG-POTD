
from collections import deque

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        result = deque()

        for x in arr:
            if not result:
                result.append([x, 1])
                continue

            if result[0][0] != x:
                front = x > result[0][0]
            elif len(result) == 1:
                front = False
            else:
                front = x > result[1][0]

            if front:
                if result[0][0] == x:
                    result[0][1] += 1
                else:
                    result.appendleft([x, 1])
            else:
                if result[-1][0] == x:
                    result[-1][1] += 1
                else:
                    result.append([x, 1])

        ans = []

        for value, count in result:
            ans.extend([value] * count)

        return ans
