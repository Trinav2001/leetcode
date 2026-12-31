class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        visit = set(deadends)
        candidate = "0000"

        if candidate in visit:
            return -1

        visit.add(candidate)
        q = deque()
        q.append(candidate)

        rotations = 0

        while q:
            for _ in range(len(q)):
                candidate = q.popleft()
                if candidate == target:
                    return rotations

                for pos in range(4):
                    for direction in [1, -1]:
                        char = int(candidate[pos])
                        new_char = (char + direction) % 10
                        new_string = candidate[:pos] + str(new_char) + candidate[pos + 1:]
                        
                        if new_string not in visit:
                            visit.add(new_string)
                            q.append(new_string)
                            
            rotations += 1
        
        return -1
                
