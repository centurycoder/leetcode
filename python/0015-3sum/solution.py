class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # set of unique triplets
        result = set()
        nums.sort()
        for i in range(len(nums)-2):

            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue

            j = i+1
            k = len(nums)-1
            while j < k:
                sum = nums[i]+nums[j]+nums[k]
                if sum == 0:
                    result.add((nums[i], nums[j], nums[k]))
                    j += 1
                elif sum < 0:
                    j += 1
                else:
                    k -= 1
        result_list = []
        for s in result:
            result_list.append(list(s))

        return result_list
