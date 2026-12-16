class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        list_res_tuple = freq.most_common(k)
        res = []
        for r in list_res_tuple:
            if k != 0:
                key,fre = r
                res.append(key)
                k -= 1
        return res
        