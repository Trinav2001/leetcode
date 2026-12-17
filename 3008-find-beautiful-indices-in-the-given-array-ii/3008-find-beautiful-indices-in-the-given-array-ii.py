class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        
        def build_lps(pattern):
            lps = [0] * len(pattern)
            i, j = 1, 0

            while i < len(pattern):
                if pattern[i] == pattern[j]:
                    j += 1
                    lps[i] = j
                    i += 1
                
                elif j == 0:
                    i += 1
                
                else:
                    j = lps[j - 1]
            
            return lps
        
        def find_matches(text, pattern):
            lps = build_lps(pattern)
            matches = []
            i, j = 0, 0

            while i < len(text):
                if text[i] == pattern[j]:
                    i += 1
                    j += 1

                    if j == len(pattern):
                        matches.append(i - len(pattern))
                        j = lps[j - 1]
                
                elif j == 0:
                    i += 1
                
                else:
                    j = lps[j - 1]
                    
            return matches
        
        a_indices = find_matches(s, a)
        b_indices = find_matches(s, b)


        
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
        