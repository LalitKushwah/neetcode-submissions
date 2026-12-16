class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for index,num in enumerate(nums):
            key = target - num
            if key in map:
                return [map.get(key), index]
            map[num] = index
        return []
     
