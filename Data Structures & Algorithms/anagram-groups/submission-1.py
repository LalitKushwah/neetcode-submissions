class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for s in strs:
            trasformed_sorted = sorted(s)
            if map.get(trasformed_sorted, None) is not None:
                map[trasformed_sorted] = map[trasformed_sorted].append(s)
            else:
                map[trasformed_sorted] = [s]
        print(map.values())

    

