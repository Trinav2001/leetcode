class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        a_indices = []
        b_indices = []

        for i in range(len(s) - len(a) + 1):
            if s[i:i + len(a)] == a:
                a_indices.append(i)

        for i in range(len(s) - len(b) + 1):
            if s[i:i + len(b)] == b:
                b_indices.append(i)

        res = []
        for i in a_indices:
            l, r = 0, len(b_indices) - 1

            while l <= r:
                m = (l + r) // 2

                if b_indices[m] < i - k:
                    l = m + 1
                
                elif b_indices[m] > i + k:
                    r = m - 1

                else:
                    res.append(i)
                    break

        return res