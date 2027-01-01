# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        if isBadVersion(1) == True:
            return 1
        res = -1
        low = 1
        high = n
        while low <= high:
            mid = (low + high) // 2
            if isBadVersion(mid):
                res = mid
                high = mid - 1
            else:
                low = mid + 1
        return res
            



        