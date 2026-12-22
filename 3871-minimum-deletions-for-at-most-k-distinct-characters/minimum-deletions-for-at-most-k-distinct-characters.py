class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f={}
        for i in s:
            if i not in f:
                f[i]=1
            else:
                f[i]+=1
        
        distinct = len(set(s))

        if distinct == k or distinct <k:
            return 0
        
        removed=0
        while(distinct > k):
            mini = float('inf')
            char = i
            for i in f:
                if f[i]< mini:
                    mini = f[i]
                    char = i
            removed +=mini
            del f[char]
            distinct -=1

        return removed
