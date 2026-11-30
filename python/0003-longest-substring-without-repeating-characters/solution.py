class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = cur_len = 0
        left = right = 0
        char_set = set()
        while right < len(s):
            if s[right] not in char_set:
                char_set.add(s[right])
                cur_len += 1
                max_len = max(max_len, cur_len)
                right += 1
            else:
                char_set.remove(s[left])
                cur_len -= 1
                left += 1

        return max_len
