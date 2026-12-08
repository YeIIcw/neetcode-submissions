class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        out = [1] * l

        prefix = 1
        for i in range(l):
            out[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(l - 1, -1, -1):
            out[i] *= suffix
            suffix *= nums[i]

        return out

