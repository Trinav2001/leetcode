class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        read = 0
        write = 0

        while read < n:
            start = read
            while read + 1 < n and chars[read] == chars[read + 1]:
                read += 1
            
            count = read - start + 1

            chars[write] = chars[start]
            write += 1

            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
            
            read += 1
        
        return write

        
        