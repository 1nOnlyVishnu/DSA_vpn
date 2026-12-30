class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mp = {}
        for char in arr:
            mp[char] = mp.get(char,0) + 1
        seen = 0

        for key,value in mp.items():
            if value == 1:
                seen += 1
                if seen == k:
                    return key

        return ""


        