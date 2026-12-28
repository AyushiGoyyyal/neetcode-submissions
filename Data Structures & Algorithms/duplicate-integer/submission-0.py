class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        c=0
        nums = sorted(nums)
        for i in range(len(nums)):
            if i == 0:
                continue
            elif nums[i] == nums[i-1]:
                return True
        return False