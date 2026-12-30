
class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)
        total = 0

        while n > 3:
            a = times[0]
            b = times[1]
            y = times[n - 2]
            z = times[n - 1]

            strategy1 = a + 2 * b + z
            strategy2 = 2 * a + y + z

            total += min(strategy1, strategy2)
            n -= 2

        if n == 3:
            total += sum(times[:3])
        elif n == 2:
            total += times[1]
        elif n == 1:
            total += times[0]

        return total
