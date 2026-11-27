class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0
        dp = [float('inf')]*(amount+1)
        coins = [c for c in coins if c<=amount]
        if not coins:
            return -1
        for c in coins:
            dp[c] = 1
        for i in range(min(coins)+1, len(dp)):
            if i in coins:
                continue
            lst = []
            for c in coins:
                if c < i :
                    lst.append(dp[i-c]+1)

            dp[i] = min(lst)
        if dp[-1] == float('inf'):
            return -1
        return dp[-1]