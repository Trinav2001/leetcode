class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
        adjacency = defaultdict(list)

        for u, v in prerequisites:
            adjacency[u].append(v)
        
        reachable = defaultdict(set)

        for start in range(numCourses):
            q = deque([start])

            while q:
                course = q.popleft()
                for nei in adjacency[course]:
                    if nei not in reachable[start]:
                        reachable[start].add(nei)
                        q.append(nei)

        output = []
        for u, v in queries:
            output.append(v in reachable[u])
        
        return output

        