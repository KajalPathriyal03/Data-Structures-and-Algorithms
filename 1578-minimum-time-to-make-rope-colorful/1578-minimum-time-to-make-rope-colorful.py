class Solution:
    def minCost(self, colors: str, neededTime: list[int]) -> int:
        prev = neededTime[0] 
        curScore =0 
        ls =list(colors)

        for i in range(1, len(colors)):
            
            if ls[i]==ls[i-1]:
                
                curScore+=min(neededTime[i], prev)
                prev=max(neededTime[i], prev)
                
            else:
                prev=neededTime[i]
        return curScore

        