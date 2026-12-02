from bisect import bisect_left
class Solution:
    def lowerBound(self, num, nums):
        i, j=0, len(nums)-1
        ans = len(nums)
        while i<=j:
            mid=(i+j)//2
            if nums[mid]>=num:
                ans = mid 
                j=mid-1
            else:
                i=mid+1
        return ans  


    def lengthOfLIS(self, nums: list[int]) -> int:
        ans = []
        if not nums:
            return 0
        ans.append(nums[0])
        for i in range(1, len(nums)):
            # ind = bisect_left(ans,nums[i])
            # print(ind, nums[i], ans)
            ind = self.lowerBound(nums[i], ans)
            if ind==len(ans):
                ans.append(nums[i])
            else:
                ans[ind]=nums[i]

        return len(ans)


        