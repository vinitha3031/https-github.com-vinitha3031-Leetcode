class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        h={0:1}
        cnt=0
        total=0
        for i in nums:
            total+=i
            target=total-k
            cnt+=h.get(target,0) 
            h[total]=h.get(total,0)+1

        return cnt