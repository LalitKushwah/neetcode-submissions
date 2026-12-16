class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map = {}
        for c in s:
            if map.get(c, None):
                map[c] = map[c] + 1
            else:
                map[c] = 1
        for c in t:
            if map.get(c, None):
                map[c] = map[c] - 1
            else:
                return False
        return sum(map.values()) == 0


