class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement_dict = {}
        for i in range(len(nums)):
            comp = target-nums[i]
            if  comp in complement_dict:
                return [complement_dict[comp],i]
            else:
                complement_dict[nums[i]] = i
        return []
        