class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1
        while left < right:
            summ = numbers[left] + numbers[right]
            # if summ is less than the target, we need to achieve a higher target, so move towards right side of the array.
            if summ < target:
                left += 1
            elif summ > target:
                right -= 1
            else:
                return [left + 1,right + 1]
        return []


        