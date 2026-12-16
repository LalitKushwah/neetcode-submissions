class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        cnt_num_list = []
        res = []
        for num in nums:
            map[num] = map.get(num, 0) + 1
        
        for num,cnt in map.items():        
            cnt_num_list.append([cnt, num])
        cnt_num_list.sort()

        while len(res) < k:
            res.append(cnt_num_list.pop()[1])
        return res