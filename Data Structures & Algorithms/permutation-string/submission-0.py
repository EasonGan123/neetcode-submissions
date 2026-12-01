class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        lengths1=len(s1)
        hashtable={}
        window={}
        for s in s1:
            hashtable[s] = hashtable.get(s,0)+1

        left = 0 


        for r in range(len(s2)):
            window[s2[r]] = window.get(s2[r], 0)+1
            if r-left+1 > len(s1):
                window[s2[left]] -= 1
                if window[s2[left]] == 0:
                    del window[s2[left]]
                left+=1
            if window == hashtable:
                return True
            

        return False
        



        