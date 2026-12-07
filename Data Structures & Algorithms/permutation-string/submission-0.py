class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        hashMap1 = {}
        hashMap2 = {}
        l = 0

        def windowMatches():
            return hashMap1 == hashMap2

        for r in range(len(s1)):
            if s1[r] in hashMap1:
                hashMap1[s1[r]] += 1
            else:
                hashMap1[s1[r]] = 1
        
        for r in range(len(s1)):    
            if s2[r] in hashMap2:
                hashMap2[s2[r]] += 1
            else:
                hashMap2[s2[r]] = 1
        
        if windowMatches():
            return True

        for r in range(len(s1), len(s2)):
            if s2[r] in hashMap2:
                hashMap2[s2[r]] += 1
            else:
                hashMap2[s2[r]] = 1
            
            hashMap2[s2[l]] -= 1
            if hashMap2[s2[l]] == 0:
                del hashMap2[s2[l]]
            l += 1

            if windowMatches():
                return True
            
        
        return False
            

