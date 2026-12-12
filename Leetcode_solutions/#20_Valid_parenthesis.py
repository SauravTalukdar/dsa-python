# Problem: Valid Parentheses
# LeetCode: #20
# Difficulty: Easy
# Approach 1: repeatedly remove "()", "[]" and "{}" until none are left. O(n^2) time, O(n) space
# Help: hint on using replace after a first attempt with a for loop
# Approach 2: Stack + Dictionary. O(n) time , O(n) space
# Help: Using a dict for matching brackets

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

#brute force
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

#stack solution
# Why a stack: the most recently opened bracket must be the first one closed (last in, first out).
# So the top of the stack is always the opener the next closing bracket has to match.
# Valid only if every closer finds its match AND nothing is left open at the end.
def isValid2(s):
    def isValid2(s):
        stack = []                                   # holds opening brackets that haven't been closed yet
        pairs = {")": "(", "]": "[", "}": "{"}       # closing bracket -> the opener it must match

        for char in s:                               # go through the string left to right
            if char in pairs:                        # it's a CLOSING bracket
                if stack and stack[-1] == pairs[char]:   # stack not empty, and the most recent opener matches
                    stack.pop()                      # the pair is done, remove the opener
                else:
                    return False                     # empty stack (nothing to close) or wrong type on top
            else:                                    # it's an OPENING bracket
                stack.append(char)                   # remember it until its closer arrives
        return len(stack) == 0                       # leftover openers mean some were never closed

# Error log:
# Bug: used s[i-1] instead of the top of the stack to find the opener
# Bug: compared the stack (a list) with "", so the empty-stack check never worked. Use `not stack`
# Bug: wrote the wrong opener in two branches. A dictionary writes each pair once
# Rule: the stack remembers unmatched openers, so decide using its top, and check it's not empty first

for i,t in enumerate(tests):
    result = isValid(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED") 

for i,t in enumerate(tests):
    result = isValid2(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED") 
    
# Signal: matching pairs where the most recent opener must close first (brackets, nesting)
# Pattern: stack. Push openers; on a closer, check the stack is non-empty and the top matches; end empty
# Traps: empty stack on a closer; leftover openers at the end    