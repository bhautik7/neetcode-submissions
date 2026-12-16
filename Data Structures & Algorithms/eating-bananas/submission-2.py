import math
class Solution:
    def getTotalHours(self,piles,k):
        totalHours=0
        for pile in piles:
            totalHours+=math.ceil(pile/k)
        return totalHours
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        low,high=1,max(piles)
        ans=float('inf')
        while low<=high:
            mid=(low+high)//2

            if self.getTotalHours(piles,mid)<=h:
                ans=min(ans,mid)
                high=mid-1
            else:
                low=mid+1
        return ans