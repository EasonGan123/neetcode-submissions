class Solution:
    def maxArea(self, heights: List[int]) -> int:

        1,2,3,4,5,6,7,7

        max0 = 0
        left, right = 0, len(heights)-1
        while left < right:
            max1=(right-left)*min(heights[left], heights[right])
            if max1>max0:
                max0=max1
            if heights[left]<heights[right]:
                left+=1
            else: 
                right -=1

        return max0