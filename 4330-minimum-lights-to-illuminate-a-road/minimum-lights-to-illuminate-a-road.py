class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        # Step 1: Mark existing bulb ranges using Difference Array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
                
        # Step 2: Prefix sum + Greedy count on contiguous dark stretches
        active = 0
        dark_len = 0
        ans = 0
        
        for i in range(n):
            active += diff[i]
            if active > 0:
                # Current spot is lit; flush any accumulated dark stretch
                if dark_len > 0:
                    ans += (dark_len + 2) // 3
                    dark_len = 0
            else:
                dark_len += 1
                
        # Flush any trailing dark stretch at the end of the road
        if dark_len > 0:
            ans += (dark_len + 2) // 3
            
        return ans
