class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map = {}
        for num in nums:
            if map.get(num, None):
                return True
            else:
                map[num] = 1
        return False