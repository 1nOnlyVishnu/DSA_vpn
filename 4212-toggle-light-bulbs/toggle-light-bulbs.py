class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        if len(bulbs) == 1:
            return bulbs
        cache = set()
        for bulb in bulbs:
            if bulb not in cache:
                cache.add(bulb)
            else:
                cache.remove(bulb)
        return sorted(list(cache))


        