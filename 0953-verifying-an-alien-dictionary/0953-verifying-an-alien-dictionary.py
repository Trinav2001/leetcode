class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        rank = {c: i for i, c in enumerate(order)}

        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]

            j = 0
            while j < min(len(w1), len(w2)) and w1[j] == w2[j]:
                j += 1
            
            if j == min(len(w1), len(w2)):
                if len(w1) > len(w2):
                    return False

            elif rank[w1[j]] > rank[w2[j]]:
                return False

        return True

