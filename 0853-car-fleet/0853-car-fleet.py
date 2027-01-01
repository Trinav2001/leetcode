class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)

        stack = []

        for pos, spd in cars:

            time = (target - pos) / spd

            if stack and time <= stack[-1]:
                continue
            
            stack.append(time)
        
        return len(stack)

        