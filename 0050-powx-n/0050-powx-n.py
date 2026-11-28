class Solution:
    def myPow(self, x: float, n: int) -> float:
        negative = n < 0

        n = abs(n)

        def dfs(n):
            if n == 0:
                return 1
            
            half = dfs(n // 2)
            # Odd
            if n % 2:
                return x * half * half
            
            # Even
            else:
                return half * half
        
        res = dfs(n)
        return 1 / res if negative else res


