class UnionFind:
    def __init__(self, size):
        self.par=[i for i in range(size)]
        self.rank=[0 for _ in range(size)]

    def findUpar(self, node):
        if self.par[node]==node:
            return node 

        self.par[node]=self.findUpar(self.par[node])
        return self.par[node]

    def union(self, u, v):
        root_u=self.findUpar(u)
        root_v=self.findUpar(v)

        if root_u==root_v:
            return 

        if self.rank[root_u]<self.rank[root_v]:
            self.par[root_u]=root_v

        elif self.rank[root_v]<self.rank[root_u]:
            self.par[root_v]=root_u

        else:
            self.par[root_u]=root_v
            self.rank[root_v]+=1
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        m=len(isConnected)
        ds=UnionFind(len(isConnected))

        for i in range(m):
            for j in range(m):
                if isConnected[i][j]==1:
                    ds.union(i, j)
        ans=0
        for i in range(m):
            if ds.par[i]==i:
                ans+=1
        return ans 
        