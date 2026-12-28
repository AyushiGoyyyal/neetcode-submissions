class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}
        ans = []
        for i in range(len(nums)):
            mid_val = target - nums[i]
            if mid_val in hm:
                ans=[i, hm[mid_val]]
                return (sorted(ans))
            hm[nums[i]] = i
            

        
            
        


