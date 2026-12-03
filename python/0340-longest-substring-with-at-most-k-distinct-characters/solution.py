class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        cur_len = max_len = 0
        left = right = 0
        chars = {}

        if k == 0:
            return 0

        while right < len(s):
            if s[right] not in chars:
                while len(chars) >= k:
                    chars[s[left]] -= 1
                    if chars[s[left]] == 0:
                        del chars[s[left]]
                    left += 1
                chars[s[right]] = 1
            elif s[right] in chars:
                chars[s[right]] += 1
                
            max_len = max(right - left + 1, max_len)
            right += 1

        return max_len
                
        
