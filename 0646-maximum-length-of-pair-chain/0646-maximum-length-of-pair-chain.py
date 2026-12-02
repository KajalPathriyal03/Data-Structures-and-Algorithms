class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        nums = sorted(pairs, key=lambda x: x[1])
        ans =[]
        ans.append(nums[0][1])

        for i in range(1, len(nums)):
            ind = bisect.bisect_left(ans, nums[i][0])
            print(ind, ans, nums[i])
            if ind == len(ans):
                ans.append(nums[i][1])
            # else:
                # ans[ind]=nums[i][1]
        return len(ans)
        