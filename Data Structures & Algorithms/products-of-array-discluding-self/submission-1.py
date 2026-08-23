class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ctr0 = nums.count(0)
        prod_arr = [0]*len(nums)
        t_prod = 1
        for i in nums:
            if i == 0:
                continue
            t_prod *= i
        for i in range(len(nums)):
            if ctr0 > 1:
                prod_arr[i] = 0
            elif ctr0 == 1:
                if nums[i] == 0:
                    prod_arr[i] = t_prod
                else:
                    prod_arr[i] = 0
            else:
                prod_arr[i] = int(t_prod/nums[i])

        return prod_arr