class Solution:
    def myPow(self, x: float, n: int) -> float:
        #binary exponentation + recurrsion
        if n == 0:
            return 1
        if n < 0:
            return 1/self.myPow(x,-n)
              #recurrence relation
        half = self.myPow(x,n//2)
        if n % 2== 0:
            return half*half
        return x*half*half

        