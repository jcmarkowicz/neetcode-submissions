class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        from collections import defaultdict 

        if len(hand) % groupSize != 0:
            return False 
        
        hm = defaultdict(int)
        for card in hand:
            hm[card] += 1
        
        n_groups = 0
        sorted_hand = sorted(hand)

        for card in sorted_hand: 
            if hm[card] > 0:
                for k in range(card, card + groupSize):
                    if hm[k] > 0:
                        hm[k] -= 1
                    else: 
                        return False 

                n_groups += 1
        
        return True 



            


