class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        n=len(distance)
        ans=0
        i=start
        while i!=destination:
            ans+=distance[i]
            i=(i+1)%n
        
        return min(ans,sum(distance)-ans)