class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start, end = 0, len(numbers) - 1
        while start < end:
            temp = numbers[start] + numbers[end]
            if temp > target:
                end -= 1
            elif temp < target:
                start += 1
            else:
                return [numbers[start], numbers[end]]
        