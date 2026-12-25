
class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        seq = [x % MOD for x in arr]
        product = 1
        zeros = 0

        for x in seq:
            if x == 0:
                zeros += 1
            else:
                product = product * x % MOD

        for i in range(k, n + 1):
            current = 0 if zeros else product
            seq.append(current)

            old = seq[i - k]

            if old == 0:
                zeros -= 1
            else:
                product = product * pow(old, MOD - 2, MOD) % MOD

            if current == 0:
                zeros += 1
            else:
                product = product * current % MOD

        return seq[n]
