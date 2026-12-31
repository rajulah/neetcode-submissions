class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) < 1:
            return 0
        if len(nums) == 1:
            return nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            pick_i = nums[i] + dp[i-2]
            not_pick_i = dp[i-1]
            dp[i] = max(pick_i, not_pick_i)
        
        return dp[-1]