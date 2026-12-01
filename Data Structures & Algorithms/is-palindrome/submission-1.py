class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned=[]

        for i in s:
            i = i.lower()
            if 'a' <= i <= 'z' or '0' <= i<= '9':
                cleaned.append(i)

        return cleaned == cleaned[::-1]


        