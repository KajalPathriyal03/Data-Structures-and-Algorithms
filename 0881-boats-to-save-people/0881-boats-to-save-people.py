class Solution:
    def numRescueBoats(self, nums: list[int], limit: int) -> int:
        nums.sort()
        i, j=0, len(nums)-1 
        boats =0
        while i<=j:
            if nums[i]+nums[j]<=limit:
                i+=1
                j-=1 
            else:
                j-=1
            boats+=1
        return boats
                


        