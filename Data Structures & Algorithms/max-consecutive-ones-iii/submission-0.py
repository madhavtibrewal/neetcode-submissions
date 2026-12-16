class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        zeroes = 0
        n = len(nums)
        ans = 0

        for right in range(n):
            zeroes += 1 if nums[right] == 0 else 0

            while zeroes > k:
                zeroes -= 1 if nums[left] == 0 else 0
                left += 1
            
            ans = max(ans, right - left + 1)
        
        return ans