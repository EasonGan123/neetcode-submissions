class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        maxlength=0

        left = 0 
        for i in range(len(s)):
            count[s[i]] = count.get(s[i],0)+1

            if sum(count.values()) - max(count.values()) > k:
                count[s[left]]-=1
                left+=1
            
            if sum(count.values()) > maxlength:
                maxlength = sum(count.values())
        
        return maxlength



        