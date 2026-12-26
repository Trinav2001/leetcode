class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        
        def build_lps(pattern):
            lps = [0] * len(pattern)
            prevLPS, i = 0, 1

            while i < len(pattern):
                if pattern[i] == pattern[prevLPS]:
                    prevLPS += 1
                    lps[i] = prevLPS
                    i += 1
                
                else:
                    if prevLPS == 0:
                        i += 1
                    
                    else:
                        prevLPS = lps[prevLPS - 1]

            return lps

        def find_indices(text, pattern):
            lps = build_lps(pattern)
            i, j = 0, 0
            res_indices = []

            while i < len(text):
                if text[i] == pattern[j]:
                    i += 1
                    j += 1
                
                else:
                    if j == 0:
                        i += 1
                    
                    else:
                        j = lps[j - 1]
                
                if j == len(pattern):
                    res_indices.append(i - j)
                    j = lps[j - 1]
            
            return res_indices
                    

        
        a_indices = find_indices(s, a)
        b_indices = find_indices(s, b)

        res = []
        j = 0

        for i in a_indices:
            while j < len(b_indices) and b_indices[j] < i - k:
                j += 1
            
            if j < len(b_indices) and b_indices[j] <= i + k:
                res.append(i)
        
        return res
        