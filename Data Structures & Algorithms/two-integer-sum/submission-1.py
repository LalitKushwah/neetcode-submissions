class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for index,num in enumerate(nums):
            key = target - num
            if map.get(key, None) is not None:
                return [map.get(key), index]
            else:
                map[num] = index
        return []
     
