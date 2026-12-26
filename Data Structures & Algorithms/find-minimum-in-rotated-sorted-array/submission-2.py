class Solution:
    def findMin(self, nums: List[int]) -> int:
        nums.sort()
        low, high = 1, len(nums) - 1        
        global_min = nums[0]
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] < global_min:
                global_min = nums[mid]
                low = mid + 1
            elif nums[mid] >= global_min:
                high = mid - 1
            
        return global_min

