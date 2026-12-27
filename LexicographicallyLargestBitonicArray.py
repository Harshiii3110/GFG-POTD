
class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        m = r - l + 1

        if m < 2 or n > 2 * m - 1:
            return [-1]

        a = max(2, n - m + 1)

        ans = list(range(r - a + 1, r + 1))
        ans.extend(range(r - 1, r - (n - a + 1), -1))

        return ans
