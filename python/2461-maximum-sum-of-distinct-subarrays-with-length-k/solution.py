from typing import List


class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        max_sum = 0
        cur_sum = 0
        left = right = 0
        dist_elems = set()
        while right < len(nums):
            if len(dist_elems) < k and nums[right] not in dist_elems:
                dist_elems.add(nums[right])
                cur_sum += nums[right]
                if len(dist_elems) == k and cur_sum > max_sum:
                    max_sum = cur_sum
                right += 1
            else:
                dist_elems.remove(nums[left])
                cur_sum -= nums[left]
                left += 1
        return max_sum
