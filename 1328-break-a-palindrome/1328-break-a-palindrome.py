class Solution:
    def breakPalindrome(self, nums: str) -> str:
        n=len(nums)
        if len(nums)<=1:
            return ""
        palindrome = list(nums)

        for i in range(n//2):
            print(i)
            if palindrome[i]!="a":
                palindrome[i]="a"
                return "".join(palindrome)

        palindrome[n-1]="b"
        return "".join(palindrome)