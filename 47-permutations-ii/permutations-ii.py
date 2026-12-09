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
        arr=[]
        for i in perms:
            arr.append(tuple(i))
        arr1= set(arr)
        arr2=[]
        for i in arr1:
            arr2.append(list(i))
        
        return arr2