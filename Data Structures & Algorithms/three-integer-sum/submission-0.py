class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        found=set()

        for i in range(len(nums)):
            target = -nums[i]
            left, right = i+1, len(nums)-1
            while left < right:
                if nums[left] + nums[right] < target:
                    left +=1
                elif nums[left] + nums[right] > target:
                    right -=1
                elif nums[left] + nums[right] == target:
                    found.add((nums[i], nums[left], nums[right]))
                    left+=1
                    right -=1
        

        
        return [list(t) for t in found]
                     
       


        