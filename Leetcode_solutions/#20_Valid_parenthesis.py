# Problem: Valid Parentheses
# LeetCode: #20
# Difficulty: Easy
# Approach 1: repeatedly remove "()", "[]" and "{}" until none are left. O(n^2) time, O(n) space
# Help: hint on using replace after a first attempt with a for loop

'''
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
An input string is valid if:
1.Open brackets must be closed by the same type of brackets.
2.Open brackets must be closed in the correct order.
3.Every close bracket has a corresponding open bracket of the same type.
Example :
Input: s = "()"
Output: true'''

#test cases
test0 = {
    'input' : {
        's' : '()'
    }, 'output' : True
}
test1 = {
    'input' : {
        's' : '('
    }, 'output' : False
}
test2 = {
    'input' : {
        's' : '()['
    }, 'output' : False
}
test3 = {
    'input' : {
        's' : '()[]'
    }, 'output' : True
}
test4 = {
    'input' : {
        's' : ''
    }, 'output' : True
}
test5 = {
    'input' : {
        's' : '()[]{}'
    }, 'output' : True
}
test6 = {
    'input' : {
        's' : '(]'
    }, 'output' : False
}
test7 = {
    'input' : {
        's' : '([])'
    }, 'output' : True
}
test8 = {
    'input' : {
        's' : '([)]'
    }, 'output' : False
}

tests = [test0,test1,test2,test3,test4,test5,test6,test7,test8]

def isValid(s):

    while '()' in s or '[]' in s or '{}' in s:
        s = s.replace('()',"")
        s = s.replace('[]',"")
        s = s.replace('{}',"")
               
    return s == ""                      

# Error log:
# About your first attempt:
# Checking i and i - 1 for ) and ( is the same idea, looking for adjacent pairs, so you were on the right track. 
# The difficulty is that removing characters inside a for loop shifts the indexes,
# and a nested bracket like "{[]}" needs several passes. That's the problem the while loop solves.

for i,t in enumerate(tests):
    result = isValid(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED") 
    