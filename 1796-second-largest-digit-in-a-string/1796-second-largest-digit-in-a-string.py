class Solution:
    def secondHighest(self, s: str) -> int:
        n = len(s)
        largest = -1
        second_largest = -1
        for char in range(n):
            if s[char].isdigit():
                digit = int(s[char])
                if digit > largest:
                   second_largest = largest
                   largest = digit
                elif digit < largest and digit > second_largest:
                     second_largest = digit
        return second_largest             


               

        