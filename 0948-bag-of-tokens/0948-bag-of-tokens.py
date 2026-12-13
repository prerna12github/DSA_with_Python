class Solution:
    def bagOfTokensScore(self, tokens: list[int], power: int) -> int:

        n = len(tokens)
        tokens.sort()
        i = 0
        j = n-1
        score = 0
        max_score = 0
        while i <= j:
            if power >= tokens[i]:
                power = power - tokens[i]
                score = score + 1
                i = i + 1
                max_score = max(max_score,score)
            elif score >= 1:
                power = power + tokens[j]
                score = score - 1   
                j = j - 1
                max_score = max(max_score,score)
            else:
                return max_score
        return max_score            


        