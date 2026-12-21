class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        rank = [1] * n
        parent = [i for i in range(n)]

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            
            return x
        
        def union(a, b):
            p1 = find(a)
            p2 = find(b)

            if p1 == p2:
                return
            
            if rank[p1] < rank[p2]:
                parent[p1] = p2
                rank[p2] += rank[p1]
            
            else:
                parent[p2] = p1
                rank[p1] += rank[p2]

        for a, b in pairs:
            union(a, b)
        
        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(i)
        
        res = list(s)

        for indices in groups.values():
            chars = [s[i] for i in indices]
            chars.sort()

            for idx, ch in zip(indices, chars):
                res[idx] = ch
        
        return ''.join(res)
