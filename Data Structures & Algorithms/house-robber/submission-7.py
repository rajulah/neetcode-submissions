class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = 0
        prev = 0

        for num in nums:
            curr = max(prev, num + prev2)
            prev2 = prev
            prev = curr
        
        return prev