class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        output = []
        graph = defaultdict(list)
        indegree = [0] * numCourses
        q = deque()

        for u, v in prerequisites:
            graph[v].append(u)
            indegree[u] += 1
        
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        while q:
            course = q.popleft()

            for nei in graph[course]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

            output.append(course)
        
        return output if len(output) == numCourses else []
        