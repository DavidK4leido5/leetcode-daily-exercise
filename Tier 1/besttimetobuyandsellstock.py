class BestTimeToBuyAndSellStock:
    def __init__(self, prices):
        self.prices = prices

    def solution(self):
        prices = self.prices
        max_profit = 0
        buy = 0
        sell = 1
        while buy < len(prices) and sell < len(prices):
            if prices[buy] > prices[sell]:
                buy = sell
                sell += 1
                continue
                
            total = prices[sell] - prices[buy]
            
            if total > max_profit:
                max_profit = total
            
            sell += 1
        
        print(max_profit)
        return total

    def solution2(self):
        prices = self.prices
        min_price = float('inf')
        max_profit = 0
        
        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price
                
        print(max_profit)
        return max_profit



# You are given an array prices where prices[i] is the price of a given stock on the ith day.
# You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.
# Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.

prices = [7, 1, 5, 3, 6, 4]
bttbss = BestTimeToBuyAndSellStock(prices)
bttbss.solution2()