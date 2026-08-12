class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1 = {}
        for i in strs:
            sorted_i = "".join(sorted(i))
            if sorted_i not in dict1:
                dict1[sorted_i] = []
                dict1[sorted_i].append(i)
            else:
                dict1[sorted_i].append(i)
        return list(dict1.values())