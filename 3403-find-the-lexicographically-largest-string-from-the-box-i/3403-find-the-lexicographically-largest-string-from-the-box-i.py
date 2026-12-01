class Solution:
    def answerString(self, word: str, numFriends: int) -> str:

        if numFriends == 1:
            return word

        n = len(word)
        maxLen = n - numFriends + 1
        ans = ""
        i = 0
        while i < n:
            j = min(i + maxLen, n)
            sub = word[i:j]
            if sub > ans:
                ans = sub
            i += 1
        return ans
