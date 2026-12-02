class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        length = len(s1)
        window = {}
        target = {}

        for r in s1:
            target[r] = target.get(r,0) +1 
        
        left = 0
        for i in range(len(s2)):
            window[s2[i]] = window.get(s2[i],0) +1 
            if i - left +1 > length:
                window[s2[left]] -= 1
                if window[s2[left]]==0:
                    del window[s2[left]]
                left+=1

            if window == target:
                return True
        return False



        
