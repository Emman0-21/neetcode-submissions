class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = sorted(s) 
        t = sorted(t)

        final_s = ''.join(s)
        final_t = ''.join(t)

        if final_s.lower() == final_t.lower():
            return True
        return False