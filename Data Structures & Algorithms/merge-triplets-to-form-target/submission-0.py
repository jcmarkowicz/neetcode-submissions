class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        
        state = [0,0,0]
        for trip in triplets: 
            ai, bi, ji = trip
            if ai <= target[0] and bi <= target[1] and ji <= target[2]:
                state = [max(ai, state[0]), max(bi, state[1]), max(ji, state[2])]
        
        if state == target: 
            return True
        else: 
            return False