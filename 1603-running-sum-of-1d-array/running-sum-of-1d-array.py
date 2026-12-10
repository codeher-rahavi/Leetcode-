class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        arr=[]
        for i in range(len(nums)):
            arr.append(sum(nums[0:i+1]))
        
        return arr
        