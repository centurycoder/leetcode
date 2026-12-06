from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        n2 = len(nums2)
        next_greater_dict = {}
        stack = []
        for i in range(n2):
            while stack and nums2[i] > nums2[stack[-1]]:
                next_greater_dict[nums2[stack.pop()]] = nums2[i]
            stack.append(i)


        result = [-1] * len(nums1)
        for i, num in enumerate(nums1):
            result[i] = next_greater_dict.get(num, -1)
        return result