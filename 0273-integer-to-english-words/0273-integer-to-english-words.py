class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"

        below_twenty = [
            "", "One", "Two", "Three", "Four", "Five", "Six", "Seven",
            "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen",
            "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen",
        ]
        tens_map = [
            "", "", "Twenty", "Thirty", "Forty",
            "Fifty", "Sixty", "Seventy", "Eighty", "Ninety",
        ]
        

        def get_string(n):
            res = []
            hundreds = n // 100
            if hundreds:
                res.append(below_twenty[hundreds] + " Hundred")
            
            last_2 = n % 100
            if last_2 >= 20:
                tens, ones = last_2 // 10, last_2 % 10
                res.append(tens_map[tens])
                if ones:
                    res.append(below_twenty[ones])
            
            elif last_2:
                res.append(below_twenty[last_2])

            return " ".join(res)

        posfix = [" Billion", " Million", " Thousand", ""]
        i = 3
        res = []
        while num:
            digits = num % 1000

            s = get_string(digits) 

            if s:
                res.append(s + posfix[i])

            num = num // 1000
            i -= 1
        
        res.reverse()
        return " ".join(res)