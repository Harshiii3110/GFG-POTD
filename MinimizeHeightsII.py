
class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        arr.sort()
        n = len(arr)

        ans = arr[n - 1] - arr[0]

        for i in range(1, n):
            if arr[i] < k:
                continue

            minimum = min(arr[0] + k, arr[i] - k)
            maximum = max(arr[i - 1] + k, arr[n - 1] - k)

            ans = min(ans, maximum - minimum)

        return ans
