from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        lookup = {0:1}
        prefixSum = 0
        found = 0
        for num in nums:
            prefixSum += num
            complement = prefixSum - k
            if complement in lookup:
                found += lookup[complement]

            if prefixSum not in lookup:
                lookup[prefixSum] = 1
            else:
                lookup[prefixSum] += 1

        return found

