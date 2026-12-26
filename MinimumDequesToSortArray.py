
class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)

        if n <= 1:
            return n

        positions = [0] * n

        for i, value in enumerate(arr):
            positions[i] = (value, i)

        positions.sort()

        peaks = 0

        for i in range(1, n - 1):
            if positions[i][1] > positions[i - 1][1] and positions[i][1] > positions[i + 1][1]:
                peaks += 1

        return peaks + 1
