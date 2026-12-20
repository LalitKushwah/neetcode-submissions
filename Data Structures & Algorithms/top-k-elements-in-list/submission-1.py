class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        result = []
        for n in nums:
            if map.get(n, None) is None:
                map[n] = 1
            else:
                map[n] += 1
        values = sorted(map.values(), reverse=True)
        inverse_dict = {val: key for key, val in map.items()}
        print("vaues", values)
        print("inverse_dict", inverse_dict)
        for i in range(k):
            result.append(inverse_dict[values[i]])
        return result
