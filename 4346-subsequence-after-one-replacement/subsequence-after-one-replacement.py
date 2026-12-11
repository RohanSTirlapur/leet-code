
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        # Find earliest matching positions
        left = [m + 1] * (n + 1)
        left[0] = -1

        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            left[i + 1] = j
            j += 1

        # Find latest matching positions
        right = [-1] * (n + 1)
        right[n] = m

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Check whether one character can be replaced
        for i in range(n):
            if left[i] + 1 < right[i + 1]:
                return True

        return False







        