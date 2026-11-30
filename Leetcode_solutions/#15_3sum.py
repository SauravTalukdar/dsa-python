# Problem: 3Sum
# LeetCode: #15
# Difficulty: Medium
# Approach 1: brute force, three loops, sort each triplet and skip repeats. O(n^3) time ,O(n) space
# (first attempt used a list for duplicate checks, which made each check O(size of result)),now used a set with tuple to reduce it
'''
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] 
such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
Notice that the solution set must not contain duplicate triplets.
Example-Input: nums = [-1,0,1,2,-1,-4]
        Output: [[-1,-1,2],[-1,0,1]]
        Explanation: 
        nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
        nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
        nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
        The distinct triplets are [-1,0,1] and [-1,-1,2].
'''

#test cases
test0 = {
    'input' : {
        'nums': [-1,0,1,2,-1,-4],
    },'output': [[-1,-1,2],[-1,0,1]]
}  

test1 = {
    'input' : {
        'nums': [0,1,1],
    },'output': []
}  

test2 = {
    'input' : {
        'nums': [0,0,0],
    },'output': [[0,0,0]]
}  

test3 = {
    'input' : {
        'nums': [0,0,0,0],
    },'output': [[0,0,0]]
} 

test4 = {
    'input' : {
        'nums': [-2,0,0,2,2],
    },'output': [[-2,0,2]]
} 

tests = [test0,test1,test2,test3,test4]

def threeSum(nums):
    seen = set()
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            for k in range(j+1,len(nums)):
                if nums[i] + nums[j] + nums[k] == 0:
                    triplet = tuple(sorted([nums[i],nums[j],nums[k]]))
                    seen.add(triplet)
    return [list(x) for x in seen]

def same(a, b):
    return sorted(sorted(x) for x in a) == sorted(sorted(x) for x in b)

for i, t in enumerate(tests):
    result = threeSum(**t['input'])
    print(i, "PASSED" if same(result, t['output']) else "FAILED")
                    

