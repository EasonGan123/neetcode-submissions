class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0 
        maxstr = 0
        for i in range(len(s)):
            right = i
            while s[right] in seen and right < len(s):
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            maxstr=max(maxstr, right-left+1)
        return maxstr
             
            




        