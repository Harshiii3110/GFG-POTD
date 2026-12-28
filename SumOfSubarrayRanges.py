
class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        def calculate(is_max):
            left = [0] * n
            right = [0] * n
            stack = []

            for i in range(n):
                while stack and (arr[stack[-1]] <= arr[i] if is_max else arr[stack[-1]] >= arr[i]):
                    stack.pop()

                left[i] = i - stack[-1] if stack else i + 1
                stack.append(i)

            stack = []

            for i in range(n - 1, -1, -1):
                while stack and (arr[stack[-1]] < arr[i] if is_max else arr[stack[-1]] > arr[i]):
                    stack.pop()

                right[i] = stack[-1] - i if stack else n - i
                stack.append(i)

            total = 0

            for i in range(n):
                total += arr[i] * left[i] * right[i]

            return total

        return calculate(True) - calculate(False)
