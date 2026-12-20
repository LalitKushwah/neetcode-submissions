class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        index = 0
        start, end = index + 1, len(nums) - 1
        result = []
        while index < len(nums) - 2:
            while start < end:
                first = nums[index]
                target = 0 - first
                temp = nums[start] + nums[end]
                if temp < target:
                    start += 1
                elif temp > target:
                    end -= 1
                else:
                    t = [nums[index], nums[start], nums[end]]
                    exist = False
                    for i in result:
                        if i == t:
                            exist = True
                    if not exist:
                        result.append([nums[index], nums[start], nums[end]])
                    break;
            index += 1
            start = index + 1
            end = len(nums) - 1
        return result
