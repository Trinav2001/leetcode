class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:

        stack = []
        
        for current in asteroids:
            if not stack:
                stack.append(current)
            
            else:
                if stack[-1] < 0 or current > 0:
                    stack.append(current)
                
                else:
                    while stack and stack[-1] > 0 and stack[-1] < abs(current):
                        stack.pop()
                    
                    if not stack or stack[-1] < 0:
                        stack.append(current)
                    
                    elif stack[-1] == abs(current):
                        stack.pop()
                        
        return stack