from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        n2 = len(nums2)
        next_greater_array = [-1] * n2
        stack = []
        for i in range(n2):
            while stack and nums2[i] > nums2[stack[-1]]:
                next_greater_array[stack.pop()] = nums2[i]
            stack.append(i)

        # build a index table for nums2
        index = {}
        for i, num in enumerate(nums2):
            index[num] = i

        result = [-1] * len(nums1)
        for i, num in enumerate(nums1):
            j = index[num]
            result[i] = next_greater_array[j]
        return result