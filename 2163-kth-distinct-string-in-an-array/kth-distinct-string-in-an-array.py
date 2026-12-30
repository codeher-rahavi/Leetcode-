class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f={}
        for i in arr:
            if i not in f:
                f[i]=1
            else:
                f[i]+=1
        
        distinct = []
        for i in f:
            if f[i]==1:
                distinct.append(i)
        
        if len(distinct) < k:
            return ""
        else:
            return distinct[k-1]
        