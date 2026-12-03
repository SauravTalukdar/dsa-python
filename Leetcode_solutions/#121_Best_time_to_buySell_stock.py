# Problem: Best Time to Buy and Sell Stock
# LeetCode: #121
# Difficulty: Easy
# Approach 1: check every buy/sell pair. O(n^2) time, O(1) space
# Approach 2: sliding window, sell pointer moves forward each pass, buy pointer jumps to any lower price. O(n) time, O(1) space
# Why safe: a lower price is at least as good a buy day for every later sell day, so the old buy day can't win

'''
You are given an array prices where prices[i] is the price of a given stock on the ith day.
You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.
Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
'''
#test cases
test0 = {'input': {'prices': [7,1,5,3,6,4]},'output': 5}
test1 = {'input': {'prices': [7,6,4,3,1]},'output': 0}
test2 = {'input': {'prices': []},'output': 0}
test3 = {'input': {'prices': [1]},'output': 0}   # one day, nothing to sell
test4 = {'input': {'prices': [1,2]},'output': 1}   # smallest profitable case
test5 = {'input': {'prices': [2,1]},'output': 0}   # price only falls
test6 = {'input': {'prices': [3,3,3]},'output': 0}   # flat prices, no profit
test7 = {'input': {'prices': [1,2,3,4,5]},'output': 4}   # rising, buy first and sell last
test8 = {'input': {'prices': [2,4,1]},'output': 2}   # the low comes AFTER the high, so it can't be used
test9 = {'input': {'prices': [3,2,6,5,0,3]},'output': 4}   # buy 2, sell 6 (the later 0 to 3 only gives 3)
test10 = {'input': {'prices': [8,10,1,2]},'output': 2}   # lowest price (1) is not the best buy day
test11 = {'input': {'prices': [2,1,2,1,0,1,2]},'output': 2}   # several dips, the last one wins

tests= [test0,test1,test2,test3,test4,test5,test6,test7,test8,test9,test10,test11]

#brute force
def maxProfit(prices):
    best = 0
    for i in range(len(prices)):  # i = the day we buy
        for j in range(i+1,len(prices)): # j = a later day to sell (always after i)
            profit = prices[j] - prices[i]  # sell price minus buy price
            best = max(best,profit) # keep the biggest profit seen
    return best

'''Sliding window -
How it works:
r (sell day) moves forward every pass. l (buy day) only changes when we find a LOWER price.
lower price found  -> l jumps to it (a cheaper buy day is better for every day after it)
same or higher     -> check the profit and keep the best; l stays (still the cheapest seen)
Each day is visited once, so it's O(n), and we only store a few numbers, so it's O(1) space.
'''
def maxProfit_2(prices):
    best = 0 
    l,r = 0,1 # l = buy day, r = sell day (always one step ahead of l)
    while r < len(prices):  # r walks through the list, one day per pass
        profit = prices[r] - prices[l] # profit if we buy on day l and sell on day r
        if prices[l] > prices[r]:   # today's price is LOWER than our buy price
            l = r  # so buy today instead: a lower price beats the old buy day
            r +=1 #increase the sell day
        elif prices[r] >= prices[l]: # today's price is the same or higher: a possible profit
            best = max(profit,best)  # record it if it's the biggest so far
            r +=1 # buy day stays the same, it's still the lowest we've seen , and we increase the sell day
    return best        

for i,t in enumerate(tests):
    result = maxProfit_2(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED")

# error log:
# Bug: first tried closing-in pointers (like Container With Most Water), which threw away buy days that could still win
# Bug: moved the buy pointer when a profit was found, so the cheapest buy day was lost
# Rule: a pointer should move only when I can say why what it leaves behind can't be part of a better answer
# Here: only the buy pointer is replaced, and only by a LOWER price