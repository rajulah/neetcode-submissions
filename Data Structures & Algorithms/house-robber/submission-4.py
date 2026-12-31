class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        dp = [-1] * (n)
        dp[0] = nums[0]
        # dp[1] = nums[1]
        dp[1] = max(nums[0], nums[1])
        dp[2] = max(nums[1], nums[2] + nums[0])
        print(dp)
        for i in range(3, len(nums)):
            pick_i = nums[i] + dp[i-2]
            not_pick_i = dp[i-1]
            # print(i, pick_i, not_pick_i)
            dp[i] = max(pick_i, not_pick_i)
            # print(dp)
        return dp[n-1]