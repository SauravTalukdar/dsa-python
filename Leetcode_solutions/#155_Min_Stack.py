# Problem: Min Stack
# LeetCode: #155
# Difficulty: Medium
# Approach 1: list plus min(self.stack) in getMin. O(n) getMin, so it breaks the O(1) rule of leetcode
# Help: none so far

'''Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.
Implement the MinStack class:
MinStack() initializes the stack object.
push(int value) pushes the element value onto the stack.
pop() removes the element on the top of the stack.
top() gets the top element of the stack.
getMin() retrieves the minimum element in the stack.
You must implement a solution with O(1) time complexity for each function.
Example 1:

Input
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]

Output
[null,null,null,null,-3,null,0,-2]

Explanation
MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin(); // return -3
minStack.pop();
minStack.top();    // return 0
minStack.getMin(); // return -2'''

#test cases
# 0. LeetCode's example
test0 = ([("push",-2),("push",0),("push",-3),("getMin",None),("pop",None),("top",None),("getMin",None)],
 [-3, 0, -2])

# 1. A single element
test1 = ([("push",5),("getMin",None),("top",None),("pop",None)],
 [5, 5])

# 2. Duplicate minimums (the important trap)
test2 = ([("push",2),("push",1),("push",1),("getMin",None),("pop",None),("getMin",None),("pop",None),("getMin",None)],
 [1, 1, 2])

# 3. Increasing pushes: the minimum never changes
test3 = ([("push",1),("push",2),("push",3),("getMin",None),("pop",None),("getMin",None),("pop",None),("top",None),("getMin",None)],
 [1, 1, 1, 1])

# 4. Decreasing pushes: the minimum changes every push, and back on every pop
test4 = ([("push",3),("push",2),("push",1),("getMin",None),("pop",None),("getMin",None),("pop",None),("getMin",None)],
 [1, 2, 3])

# 5. Mixed with a negative, and the top differs from the minimum
test5 = ([("push",0),("push",-5),("push",10),("getMin",None),("top",None),("pop",None),("top",None),("getMin",None),("pop",None),("getMin",None)],
 [-5, 10, -5, -5, 0])

# 6. The minimum is the first item pushed
test6 = ([("push",1),("push",5),("push",3),("getMin",None),("pop",None),("pop",None),("getMin",None)],
 [1, 1])

# 7. Pop the minimum, then push a new one
test7 = ([("push",2),("push",0),("push",3),("pop",None),("pop",None),("getMin",None),("push",1),("getMin",None),("top",None)],
 [2, 1, 1])

tests = [test0, test1, test2, test3, test4, test5, test6, test7]

#brute force
class MinStack:
    def __init__(self):
        self.stack = []

    def push(self,val):
        self.stack.append(val)    

    def pop(self):
        if self.stack:
            self.stack.pop()

    def top(self):
        if self.stack:
            return self.stack[-1]

    def getMin(self):
        if self.stack:
            return min(self.stack)

def run(ops):
    s = MinStack()
    results = []
    for op, arg in ops:
        if op == "push":     s.push(arg)
        elif op == "pop":    s.pop()
        elif op == "top":    results.append(s.top())
        elif op == "getMin": results.append(s.getMin())
    return results

for i, (ops, expected) in enumerate(tests):
    result = run(ops)
    print(i, "PASSED" if result == expected else "FAILED", result, expected)    
