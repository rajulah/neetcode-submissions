class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(index, curr, curr_sum):  
            # print("enter: ", index, curr, curr_sum)              
            if curr_sum == target:
                result.append(curr.copy())
                return
            if curr_sum > target or index == len(nums):
                return
            
            curr.append(nums[index])
            curr_sum += nums[index]
            backtrack(index, curr, curr_sum)

            curr.pop()
            curr_sum -= nums[index]
            backtrack(index+1, curr, curr_sum)
        
        backtrack(0, [], 0)
        return result


        """
        It's still **pick or skip**, but the question changes:

- **Subsets:** “Do I take this number once or not at all?”
- **Combination Sum:** “Do I take **one more** of this number, or am I **done** with it?”

For `nums = [2, 3]`, `target = 7`, follow the branch that finds `[2, 2, 3]`:

```plaintext
backtrack(0, [], 0)          → Pick 2. Stay at index 0.
backtrack(0, [2], 2)         → Pick another 2. Stay at index 0.
backtrack(0, [2, 2], 4)      → Done with 2. Move to index 1.
backtrack(1, [2, 2], 4)      → Pick 3. Stay at index 1.
backtrack(1, [2, 2, 3], 7)   → Target reached. Save and return.
```

Notice how **skipping&#x20;**`2`**&#x20;keeps the two copies you already picked**. Your `pop()` only undoes the latest pick before trying the skip branch.

Your recall cue for both problems: **Pick → can I reuse it? Stay if yes, advance if no. Skip → always advance.**

backtrack(0, [2, 2], 4)
    Pick 2 → backtrack(0, [2, 2, 2], 6)
                 Pick 2 → backtrack(0, [2, 2, 2, 2], 8)
                              8 > 7 → return
                 Undo  → backtrack(1, [2, 2, 2], 6)
                              Try 3 → 9 > 7. No solution here.
                 Return to the call with [2, 2].

    Undo  → backtrack(1, [2, 2], 4)
                 Pick 3 → backtrack(1, [2, 2, 3], 7)
                              7 == 7 → save and return

"""