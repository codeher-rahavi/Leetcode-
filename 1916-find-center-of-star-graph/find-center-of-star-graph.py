class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        f={}
        for i,j in edges:
            if i not in f:
                f[i]=1
            
            if j not in f:
                f[j]=1
            
            f[i]+=1
            f[j]+=1
        m=0

        for i in f:
            if f[i]>m:
                m=f[i]
                ans = i

        return ans

