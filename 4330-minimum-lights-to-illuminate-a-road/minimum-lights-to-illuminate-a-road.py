class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        right=-1
        for i in range(n):
            if lights[i]>0:
               right  = max(right,i+lights[i])
            elif i<=right:
                lights[i]=-1
                       
        
        left=n
        for i in range(n-1,-1,-1):
            if lights[i]>0:
                left = min(left,i-lights[i])
            elif i>=left:
                lights[i]=-1
        
        i=0
        bulb=0
        while i<n:
            if lights[i]==0:
                bulb+=1
                i+=3
            else:
                i+=1

        return bulb

        