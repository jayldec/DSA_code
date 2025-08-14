# You are given an array prices where prices[i] is the price of a given stock on the ith day.
#
# You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.
#
# Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.
#
# Example 1:
#
# Input: prices = [7,1,5,3,6,4]
# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
# Example 2:
#
# Input: prices = [7,6,4,3,1]
# Output: 0
# Explanation: In this case, no transactions are done and the max profit = 0.
#
# Constraints:
#
# 1 <= prices.length <= 105
# 0 <= prices[i] <= 104

from collections import defaultdict

from collections import defaultdict


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minvalue = prices[0]
        maxvalue = 0
        for i in range(len(prices)):
            if prices[i] < minvalue:
                minvalue = prices[i]
            if prices[i] - minvalue > maxvalue:
                maxvalue = prices[i] - minvalue
        return maxvalue

# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         min_price = float('inf')
#         max_profit = 0
#         for current_price in prices:
#             min_price = min(current_price, min_price)
#             max_profit = max(max_profit, current_price - min_price)
#         return max_profit

# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         minprice = prices[0]
#         maxprofit = 0
#         for i in range(1,len(prices)):
#             if prices[i] < minprice:
#                 minprice = prices[i]
#             if prices[i] -minprice > maxprofit:
#                 maxprofit = prices[i] -minprice

#         return maxprofit

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit=0
        minprice=prices[0]
        for i in prices:
            if i<minprice:
                minprice=i
            if i-minprice>maxprofit:
                maxprofit=i-minprice
        return maxprofit

