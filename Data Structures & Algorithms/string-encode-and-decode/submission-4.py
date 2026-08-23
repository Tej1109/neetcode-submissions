class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += str(len(i)) + "#"+i
        print(res)
        return res
                


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i<len(s):
            if s[i+1] == "#":
                l1 = int(s[i])
                st = i+2
            elif s[i+2] == "#":
                st = i+3
                l1 = int(s[i:i+2])
            else:
                st = i+4
                l1 = int(s[i:i+3])

            res.append(s[st: st+l1])
            i = st+l1
        return res
