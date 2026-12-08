class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        rank = [1] * n
        parent = [i for i in range(n)]

        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            
            return parent[x]
        
        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA == rootB:
                return
            
            if rank[rootA] < rank[rootB]:
                parent[rootA] = rootB
            
            elif rank[rootA] > rank[rootB]:
                parent[rootB] = rootA
            
            else:
                parent[rootB] = rootA
                rank[rootA] += 1
        
        for a, b in pairs:
            union(a, b)
        
        group = defaultdict(list)

        for i in range(n):
            root = find(i)
            group[root].append(i)

        res = list(s)

        for indices in group.values():
            chars = [s[i] for i in indices]
            chars.sort()

            for idx, ch in zip(indices, chars):
                res[idx] = ch
        
        return ''.join(res)
    