class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        perms =[[]]
        for n in nums :
            new_perms = []
            for p in perms :
                for i in range(len(p)+1):
                    p_copy = p.copy()
                    p_copy.insert(i,n)
                    new_perms.append(p_copy)
            perms=new_perms
        f={}
        for i in perms:
            key = tuple(i)
            if key not in f:
                f[key]=1
            else:
                f[key]+=1
        
        arr=[]
        for i in f:
            arr.append(list(i))

        return arr