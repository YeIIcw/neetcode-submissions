class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_map = {}

        for i in range(len(nums)):
            nums_map[nums[i]] = i

        lo = nums[0]
        lo_index = 0
        hi_index = 0

        for i in range(1, len(nums)):
            need = target - lo
            if need in nums_map and nums_map[need]!=lo_index:
                hi_index = nums_map[need]
                break
            else:
                lo_index = i
                lo = nums[lo_index]
            
        return [lo_index,hi_index]