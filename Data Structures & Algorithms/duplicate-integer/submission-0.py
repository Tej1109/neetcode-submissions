class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_dup = set()
        for i in nums:
            if i in set_dup:
                return True
            set_dup.add(i)
        return False

            