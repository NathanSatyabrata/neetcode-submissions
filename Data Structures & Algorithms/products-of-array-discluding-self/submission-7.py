class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = [1] * len(nums)

        prefix = nums[0]

        for i in range(1, len(nums)):
            ans[i] = prefix
            prefix *= nums[i]
            
        suffix = nums[-1]
        for j in range(len(nums) - 2, -1, -1):
            ans[j] *= suffix
            suffix *= nums[j]
        return ans

        