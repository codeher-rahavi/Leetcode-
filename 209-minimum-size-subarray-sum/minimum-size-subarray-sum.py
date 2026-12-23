class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0 
        current_sum =0
        minimum = float('inf')

        for i in range(len(nums)):
            current_sum +=nums[i] 
            while current_sum>=target:
                minimum = min(minimum,  i-left +1)
                current_sum -= nums[left]
                left+=1
        
        if minimum == float('inf'):
            return 0
        else:
            return minimum
        