class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        

        count = [0] * 10001

        for num in nums:
            count[num] += 1
        
        points = [0] * 10001
        for i in range(10001):
            points[i] = i * count[i]
        
        dp = [0] * 10001
        for i in range(10001):
            if i == 0 or i == 1:
                dp[i] = points[i]
            else:
                dp[i] = max(dp[i-1], dp[i-2]+points[i])
        
        return dp[10000]


        
