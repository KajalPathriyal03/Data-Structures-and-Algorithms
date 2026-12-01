class Solution:
    def bagOfTokensScore(self, nums: list[int], power: int) -> int:
        nums.sort()
        i, j=0, len(nums)-1 
        score=0
        maxi=0
        while i<=j:
            if nums[i]<=power:
                score+=1
                power-=nums[i]
                i+=1
                maxi=max(maxi, score)
            elif score>=1:
                score-=1
                power+=nums[j]
                j-=1
            else:
                return maxi
            

        return maxi 

        