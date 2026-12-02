# Problem: Container With Most Water
# LeetCode: #11
# Difficulty: Medium
# Approach 1: nested loops, calculate area for every pair. Time: O(n^2) | Space: O(1)
# Approach 2: two pointers from both ends, always move the pointer at the shorter line. Time: O(n) | Space: O(1)
# Why safe: the shorter line limits the area, so keeping it and shrinking the width can't give a better container.
'''
You are given a list of numbers called height. Each number represents the height of a vertical line,
and the lines are placed at different positions along the x-axis, with equal spacing.
You need to choose two lines that, together with the x-axis, can hold the maximum amount of water.
Example
height = [1,8,6,2,5,4,8,3,7]
Each number represents a line's height, and the distance between two lines represents the container's width.
How is the water capacity calculated?
You choose two lines, for example:
- Line at index 1, height 8
- Line at index 8, height 7
The width between them is: 8-1=7
But the water can't be higher than the shorter line, otherwise it spills over.
So the effective height is: min(8,7)=7
Therefore, the area of water they can hold is 7x7=49
That's the maximum area in this example.
'''

#test cases
test0 = {
        'input': {'height': [1,8,6,2,5,4,8,3,7]},
        'output': 49
    }
    
test1 = {
        'input': {'height': [1,1]},
        'output': 1
    }
test2 = {  
        'input': {'height': [1,2,3,4,5]},
        'output': 6
    }

    # Test 3: Decreasing heights
test3 = {
        'input': {'height': [5,4,3,2,1]},
        'output': 6
    }

    # Test 4: Tall lines but small width
test4 = {
        'input': {'height': [10,1,10]},
        'output': 20
    }

    # Test 5: One very tall line
test5 = {
        'input': {'height': [1,100,1]},
        'output': 2
    }

    # Test 6: All equal heights
test6 = {
        'input': {'height': [5,5,5,5]},
        'output': 15
    }

    # Test 7: Uneven heights
test7 = {
        'input': {'height': [2,9,4,3,7]},
        'output': 21
    }

    # Test 8: Large width, small limiting height
test8 = {
        'input': {'height': [3,1,2,5,2,4]},
        'output': 15
    }

    # Test 9: Maximum at interior positions
test9 =  {
        'input': {'height': [1,3,2,5,25,24,5]},
        'output': 24
    }
tests = [test0,test1,test2,test3,test4,test5,test6,test7,test8,test9]

#brute force
def most_water(height):
    best = 0 # largest area found so far
    for i in range(len(height)): # left line
        for j in range(i+1,len(height)):  # right line, always to the right of i
            width = j - i  # distance between the two lines
            water_level = min(height[i],height[j]) # the shorter line limits the water
            area = width * water_level
            if area > best:
                best = area # keep the largest
    return best

'''
Two-pointer approach-
Why moving the shorter pointer is safe:
the area is width * (shorter line). If the left line is shorter, keeping it and moving r inward
only shrinks the width, and the height can't exceed the left line. So every other container
with this left line is worse or equal. Drop it and move l.
Each pass moves one pointer, so the loop ends after about n steps.
'''
def most_water_2(height):
    best = 0
    l,r = 0,len(height) - 1  # start with the widest container
    while l < r:
        width = r - l  
        water_level = min(height[l],height[r])  # the shorter line limits the water
        area = width * water_level
        if area > best:
            best = area  # update on every pass, before moving
        if height[l] < height[r]:
            l +=1   # left is the limit: no container using it can do better, so drop it
        elif height[r] <= height[l]:
            r -= 1  # the right line is the limit (or they're equal, so either move is safe)
    return best                          

for i,t in enumerate(tests):
    result = most_water_2(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED")

# Error log:
# Bug: an if/elif chain where i did not have a branch for equal values left the pointers unmoved, so the loop never ended
# Rule: every pass must move at least one pointer. Check each chain with "what if the two values are equal?"    



    