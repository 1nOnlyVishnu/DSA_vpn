class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        cache = set()
        for num in nums:
            if num in cache:
                return num
            cache.add(num)
        return None
        