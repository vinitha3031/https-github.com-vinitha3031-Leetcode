class Solution:
    def countInterestingSubarrays(self, nums: List[int], modulo: int, k: int) -> int:
        h={0:1}
        count=0
        curr=0
        for i in nums:
            if i%modulo==k:
                curr+=1
            target=(curr-k)%modulo
            count+=h.get(target,0)
            h[curr%modulo]=h.get(curr%modulo,0)+1
            
        
        print(h)
        return count
    


            
            
            
                
        

            
        

            

        