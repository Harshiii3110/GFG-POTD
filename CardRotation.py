
from collections import deque

class Solution:
    def rotation(self, n: int) -> list[int]:
        dq = deque()

        for k in range(n, 0, -1):
            dq.appendleft(k)
            dq.rotate(k)

        return list(dq)
