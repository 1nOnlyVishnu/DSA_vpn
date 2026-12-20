class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        res = '#'
        start = 0
        end = len(letters) - 1
        while start <= end:
            mid = start + (end - start) // 2
            if letters[mid] == target:
                start = mid + 1
            elif letters[mid] < target:
                start = mid + 1
            elif letters[mid] > target:
                res = letters[mid]
                end = mid - 1
            
        if res == '#':
            return letters[0]
        return res
            

        