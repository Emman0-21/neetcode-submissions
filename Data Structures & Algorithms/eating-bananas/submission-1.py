class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo = 1
        hi = max(piles)
        min_k = max(piles)

        while(lo != hi):
            k = (lo + hi) // 2
            
            curr_h = 0
            for i in range(len(piles)):
                curr_h += (-(-piles[i]//k)) # Ceiling division
            
            if(curr_h <= h):
                min_k = min(min_k, k)
                hi = k
            else:
                lo = k + 1
        
        return min_k


        