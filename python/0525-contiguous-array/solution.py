class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        lookup = {0:-1}
        prefixSum = 0
        max = 0
        for i, num in enumerate(nums):
            prefixSum += 1 if num==1 else -1
            if prefixSum in lookup:
                dist = i - lookup[prefixSum]
                if dist > max:
                    max = dist
            else:
                lookup[prefixSum] = i
                
            
        return max
