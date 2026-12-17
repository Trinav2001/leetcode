class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [1] * n
    
    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        
        return x
    
    def union(self, x1, x2):
        p1, p2 = self.find(x1), self.find(x2)
        
        if p1 == p2:
            return False
        
        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
            self.rank[p1] += self.rank[p2]
        
        else:
            self.parent[p1] = p2
            self.rank[p2] += self.rank[p1]
        
        return True


class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        uf = UnionFind(len(accounts))

        emailToAcc = {} # Email -> index of Acc

        for i, a in enumerate(accounts):
            for e in a[1:]:
                if e in emailToAcc:
                    uf.union(i, emailToAcc[e])
                
                else:
                    emailToAcc[e] = i
        
        emailGroups = defaultdict(list) # index of Acc -> list of emails

        for e, i in emailToAcc.items():
            leader = uf.find(i)
            emailGroups[leader].append(e)
        
        res = []
        for i, email in emailGroups.items():
            name = accounts[i][0]
            res.append([name] + sorted(emailGroups[i]))
        
        return res
        