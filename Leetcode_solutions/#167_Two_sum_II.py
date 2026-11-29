# Problem: Two Sum II (sorted input)
# LeetCode: #167
# Difficulty: Medium
# Approach 1: nested loops, check every pair. O(n^2) time, O(1) space
# Approach 2: two pointers from both ends, move the one that fixes the sum. O(n) time, O(1) space
# Pattern: sorted array + target sum → two pointers closing in

'''
Given a list of numbers sorted in ascending order and a target number,
find the two numbers (at different positions) that add up to the target.
Return their positions as [first, second], counting positions from 1(1-indexed)(not 0).
There is always exactly one answer.
Only constant extra space is allowed (no dictionary or extra list).

Example: numbers = [2, 7, 11, 15], target = 9
         2 + 7 = 9, positions 1 and 2  →  [1, 2]
'''

#test cases
test0 = {
    'input' : {
        'nums': [2,7,11,15],
        'target': 9,
    },'output': [1,2]
}  

test1 = {
    'input' : {
        'nums': [2,3,4],
        'target': 6,
    },'output': [1,3]
}  

test2 = {
    'input' : {
        'nums': [-1,0],
        'target': -1,
    },'output': [1,2]
}  

test3 = {
    'input' : {
        'nums': [2,2,5],
        'target': 4,
    },'output': [1,2]
}  

test4 = {
    'input' : {
        'nums': [-3,-1,2,5],
        'target': 4,
    },'output': [2,4]
} 

tests = [test0,test1,test2,test3,test4]

#brute force
def two_sum_II(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] + nums[j] == target:
                return [i+1,j+1] 

#two - pointer approach
def two_sum_II_2(nums,target):
    left = 0
    right = len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left + 1,right + 1] # +1 because positions are 1-indexed
        elif total < target:
            left +=1 # too small: the left value can't work with anything, drop it,and increase the left pointer
        elif total > target:
           right -=1 # too big: the right value can't work with anything, drop it,and decrease the left pointer

for i,t in enumerate(tests):
    result = two_sum_II_2(**t['input'])
    print(i, "PASSED" if result == t['output'] else "FAILED")

