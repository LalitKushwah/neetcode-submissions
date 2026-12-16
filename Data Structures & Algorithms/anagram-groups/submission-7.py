from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l = defaultdict(list)
        for s in strs:
            word = "".join(sorted(s))
            l[word].append(s)
        return list(l.values())

        

    

