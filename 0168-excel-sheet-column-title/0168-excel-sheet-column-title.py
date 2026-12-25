class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        if columnNumber == 0:
            return ""
        
        last_letter = chr(ord('A') + (columnNumber - 1) % 26)
        remaining = (columnNumber - 1) // 26
        return self.convertToTitle(remaining) + last_letter
        