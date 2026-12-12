class Solution:
    def reverse(self, x: int) -> int:
        rev = 0
        sign = 1

        if x < 0:
            sign = -1
            x = -x

        limit = 2**31 if sign == -1 else 2**31 - 1

        while x > 0:
            digits = x % 10

            # Check before updating rev
            if rev > limit // 10 or (rev == limit // 10 and digits > limit % 10):
                return 0

            rev = rev * 10 + digits
            x //= 10

        return rev * sign