class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums = sorted(nums)
        i = 0
        j = len(nums) - 1
        minMaxPairSum = -1
        while i < j:
            currPairSum = nums[i] + nums[j]
            minMaxPairSum = max(currPairSum, minMaxPairSum)
            i += 1
            j -= 1

        return minMaxPairSum

        