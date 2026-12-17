class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        global_max = 0
        for num in nums_set:
            local_length = 0
            if (num - 1) not in nums_set:                
                while (num + 1) in nums_set:
                    local_length += 1
                    num = num + 1
            global_max = max(global_max, local_length + 1)
        return global_max
