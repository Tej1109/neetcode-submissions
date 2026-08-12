class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1 = {}
        for i in strs:
            sorted_i = "".join(sorted(i))
            if sorted_i not in dict1:
                dict1[sorted_i] = []
            else:
                continue
        for j in strs:
            j_srt = "".join(sorted(j))
            dict1[j_srt].append(j)
        return list(dict1.values())