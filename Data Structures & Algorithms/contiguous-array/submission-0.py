class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first = {0: -1}
        ans = 0
        bal = 0

        for j, x in enumerate(nums):
            bal += 1 if x else -1
            if bal in first:
                ans = max(ans, j - first[bal])
            else:
                first[bal] = j
        
        return ans