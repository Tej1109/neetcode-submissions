class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1 = {}
        arr = [[] for _ in range(len(nums) + 1)]

        for i in nums:
            if i in dict1:
                dict1[i] += 1
            else:
                dict1[i] = 1
        
        output = []
        ctr = 0
        for i in dict1:
            arr[dict1[i]].append(i) 
        for i in range(len(arr) - 1, -1, -1):
            if ctr == k:
                break
            if arr[i]:
                output.extend(arr[i])
                ctr+= len(arr[i])
        return output

        


