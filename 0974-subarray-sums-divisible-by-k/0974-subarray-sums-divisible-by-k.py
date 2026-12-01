class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        hashmap={0:1}
        pre=[0]
        total=0     
        for x in nums:
            total+=x
            a=total%k
            if a not in hashmap:
                hashmap[a]=1
            else:
                hashmap[a]+=1
            pre.append(total)

        ans=0
        for i in hashmap:
            n=hashmap[i]
            ans+=n*(n-1)//2
        
        return ans
