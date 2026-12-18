from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        ans = max(piles)

        while l <= r:
            mid = (l + r) // 2
            hours = 0

            for value in piles:
                hours += ceil(value / mid)

            if hours > h:
                l = mid + 1
            else:
                r = mid - 1
                ans = min(mid, ans)

        return ans