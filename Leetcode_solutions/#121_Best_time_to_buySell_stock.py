# Problem: Best Time to Buy and Sell Stock
# LeetCode: #121
# Difficulty: Easy
# Approach 1: check every buy/sell pair. O(n^2) time, O(1) space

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

def stock(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i+1,len(prices)):
            profit = prices[j] - prices[i]
            best = max(best,profit)
    return best

for i,t in enumerate(tests):
    result = stock(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED")

