class Solution:
    def isHappy(self, n: int) -> bool:
        List = []
        while n not in List:
            List.append(n)
            sums = 0
            while n>0:
                sums += (n%10)**2
                n //= 10

            if sums == 1:
                return True
            
            n = sums
        return False