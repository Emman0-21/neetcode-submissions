class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        seen = set()

        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            if key not in seen:
                res[key] = []
            res[key].append(strs[i])
            seen.add(key)

        return list(res.values())

































