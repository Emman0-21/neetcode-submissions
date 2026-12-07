class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            length = len(strs[i])
            strs[i] = str(length) + "#" + strs[i]

        s = "".join(strs)
        return s
        

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
        
            length = int(s[i:j])

            j += 1

            strs.append(s[j:j + length])

            i = j + length
        
        return strs

