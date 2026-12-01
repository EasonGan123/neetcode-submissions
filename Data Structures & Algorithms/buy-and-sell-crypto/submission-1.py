class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_diff=0
        for i in range(len(prices)-1):
            left,right=i,i+1
            while right != len(prices):
                difference=prices[right]-prices[left]
                if difference>max_diff:
                    max_diff=difference
                right +=1
        return max_diff









        