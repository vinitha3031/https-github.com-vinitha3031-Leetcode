class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        a=[num1,num2,num3]

        for j in range(len(a)):
            if a[j]<=1000:
                a[j]=str(a[j]).zfill(4)
            elif a[j]<=10:
                a[j]=str(a[j]).zfill(4)
            else:
                a[j]=str(a[j]).zfill(4)
        
        ans=""
        for i in range(4):
            ans+=str(min(int(a[0][i]),int(a[1][i]),int(a[2][i])))
        print(ans)
        return int("".join(map(str, ans)))

    
