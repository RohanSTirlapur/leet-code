class Solution:
    def maximumSaleItems(self, items, budget):
        n = len(items)

        # Count frequencies of each factor
        freq = [0] * (n + 1)
        for factor, price in items:
            freq[factor] += 1

        # Count eligible free-item types for each factor
        gain = [0] * (n + 1)

        for f in range(1, n + 1):
            count = 0
            for multiple in range(f, n + 1, f):
                count += freq[multiple]
            gain[f] = count - 1

        min_price = min(price for factor, price in items)

        # Collect useful special purchases
        candidates = []
        for factor, price in items:
            if gain[factor] > 0 and price < 2 * min_price:
                candidates.append((price, gain[factor]))

        candidates.sort()

        answer = 0

        # Buy special copies in increasing price order
        for price, count in candidates:
            take = min(count, budget // price)

            answer += 2 * take
            budget -= take * price

        # Buy regular copies using remaining budget
        answer += budget // min_price

        return answer
        