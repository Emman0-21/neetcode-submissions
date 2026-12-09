class Solution:
    def minWindow(self, s: str, t: str) -> str:
        hashMapS = {}
        hashMapT = {}
        l = 0
        minS = float("inf")
        start = 0

        for r in range(len(t)):
            if t[r] in hashMapT:
                hashMapT[t[r]] += 1
            else:
                hashMapT[t[r]] = 1

        need = len(hashMapT)
        have = 0
        for r in range(len(s)):
            if s[r] in hashMapS:
                hashMapS[s[r]] += 1
            else:
                hashMapS[s[r]] = 1

            if s[r] in hashMapT and hashMapS[s[r]] == hashMapT[s[r]]:
                have += 1
            
            while have == need:
                if r - l + 1 < minS:
                    start = l
                    minS = r - l + 1
                hashMapS[s[l]] -= 1
                if s[l] in hashMapT and hashMapS[s[l]] < hashMapT[s[l]]:
                    have -= 1
                l += 1
            
        
        return s[start:start + minS] if minS != float("inf") else ""