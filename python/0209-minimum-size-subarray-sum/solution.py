class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_len = len(nums) + 1
        left = right = 0
        cur_sum = 0
        while right < len(nums):
            cur_sum += nums[right]
            while cur_sum >= target:
                min_len = min(min_len, right - left + 1)
                cur_sum -= nums[left]
                left += 1
            right += 1                           

        if min_len == len(nums) + 1:
            return 0
        return min_len
