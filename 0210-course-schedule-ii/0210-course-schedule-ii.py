class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)
        output = []
        indegree = [0] * numCourses
        q = deque()

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1
        
        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)

        while q:
            course = q.popleft()

            for nei in graph[course]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
            
            output.append(course)
        
        return output if len(output) == numCourses else []
        

        