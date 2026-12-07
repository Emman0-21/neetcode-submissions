class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashMap = {}
        l = 0
        res = 0

        for r in range(len(s)):
            if s[r] in hashMap:
                hashMap[s[r]] += 1
            else:
                hashMap[s[r]] = 1
        
            most_frequent = max(hashMap.values())
            window_length = r - l + 1

    
            while window_length - most_frequent > k:
                hashMap[s[l]] -= 1
                l += 1
                most_frequent = max(hashMap.values())
                window_length = r - l + 1
            
            res = max(res, r - l + 1)
        
        return res
            
            
            


