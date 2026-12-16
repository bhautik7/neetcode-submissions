class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def requiredDayToShip(weights,capacity):
            req_days=1
            capacity_load=0

            for weight in weights:

                if capacity_load+weight>capacity:
                    req_days+=1
                    capacity_load=weight
                else:
                    capacity_load+=weight
            
            return req_days

        
        low,high=max(weights),sum(weights)
        ans=float('inf')
        while low<=high:
            mid=(low+high)//2

            if requiredDayToShip(weights,mid)<=days:
                ans=min(ans,mid)
                high=mid-1
            else:
                low=mid+1
        
        return ans