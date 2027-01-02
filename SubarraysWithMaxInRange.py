
class Solution:
    def countSubarrays(self, arr, l, r):
        def count(limit):
            total = 0
            current = 0

            for num in arr:
                if num <= limit:
                    current += 1
                else:
                    current = 0

                total += current

            return total

        return count(r) - count(l - 1)
