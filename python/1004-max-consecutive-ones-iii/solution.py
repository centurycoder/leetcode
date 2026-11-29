from typing import List


class Solution:
    def longestOnesMine(self, nums: List[int], k: int) -> int:
        prefix = [0] * len(nums)
        # build prefix array
        for i, num in enumerate(nums):
            if i == 0:
                prefix[i] = num
            else:
                prefix[i] = prefix[i-1] + num

        window = 0
        i = 0
        while (i + window) < len(nums):
            # if count of 0 <= k, then increase window
            if window + 1 - (prefix[i+window]-prefix[i] +nums[i]) <= k:
                window += 1
            else:
                i += 1

        return window

    def longestOnes(self, nums: List[int], k: int) -> int:
        max_length = 0
        left = right = 0
        num_zeros = 0

        while right < len(nums):
            if nums[right] == 0:
                num_zeros += 1

            if num_zeros > k:
                # need to shrink window(move left)
                # step 1 - skip all 1s
                while nums[left] == 1:
                    left += 1
                # left now stop at a 0, skip it and we get a budget of 0
                left += 1
                num_zeros -= 1

            # now we have eligible 0s, count length
            cur_length = right - left + 1
            if cur_length > max_length:
                max_length = cur_length
            right += 1

        return max_length




        

