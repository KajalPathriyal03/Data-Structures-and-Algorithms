class Solution:
    def rec(self, i, sign, nums):
        if i>=len(nums):
            return 0 
        if (i, sign) in self.dp:
            return self.dp[(i, sign)]
        take =0

        if sign & 1:
            take = -nums[i]+self.rec(i+1, not sign, nums)
        else:
            take = nums[i]+self.rec(i+1, not sign, nums)
        not_take = self.rec(i+1, sign, nums)
        self.dp[(i, sign)]= max(take, not_take)
        return self.dp[(i, sign)]

    def maxAlternatingSum(self, nums: List[int]) -> int:
        self.dp={}
        return self.rec(0, 0, nums)