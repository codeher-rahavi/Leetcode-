class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n=len(nums)
        closest = float('inf')

        for i in range(n):
            if i>0 and i==i+1:
                continue
            
            low,high = i+1,n-1
            while low<high:
                current_sum = nums[i]+nums[low]+nums[high]

                if abs(current_sum - target) < abs(closest - target):
                    closest = current_sum

                if current_sum == target:
                    return current_sum
                elif current_sum < target:
                    low+=1
                else:
                    high-=1        
        
        return closest