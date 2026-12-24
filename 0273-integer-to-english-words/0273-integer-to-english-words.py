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
            hundreds = n // 100
            res = []

            if hundreds:
                res.append(below_twenty[hundreds] + " Hundred")
            
            last_two_digits = n % 100

            if last_two_digits >= 20:
                tens, ones = last_two_digits // 10, last_two_digits % 10
                res.append(tens_map[tens])
                if ones:
                    res.append(below_twenty[ones])
            
            elif last_two_digits:
                res.append(below_twenty[last_two_digits])
            
            return " ".join(res)



        posfix = [" Billion", " Million", " Thousand", ""]
        i = 3

        res = []

        while num:
            digits = num % 1000
            s = get_string(digits)

            if s:
                res.append(s + posfix[i])
            
            num //= 1000
            i -= 1
        
        res.reverse()
        return " ".join(res)
        

        


        