# Problem: Minimum Size Subarray Sum
# LeetCode: #209
# Difficulty: Medium
# Approach 1: check every subarray. O(n^3) time (the sum() inside is O(n))
# Help: brute force needed a failing test input from me (tests passed by luck), then fixed it myself
# Approach 2: sliding window, recomputing sum(nums[i:j]) each pass. O(n^2) time, O(n) space (slices)
'''
Given an array of positive integers nums and a positive integer target, 
return the minimal length of a subarray whose sum is greater than or equal to target. 
If there is no such subarray, return 0 instead.
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.
'''

#test cases
test0 = {
        'input': {'nums': [2,3,1,2,4,3],
        'target': 7,
        },'output': 2
    }
test1 = {
        'input': {'nums': [1,4,4],
        'target': 4,
        },'output': 1
    }
test2 = {
        'input': {'nums': [1,5,6],
        'target': 6,
        },'output': 1
    }
test3 = {
        'input': {'nums': [1,1,1,1,1,1,1,1],
        'target': 11,
        },'output': 0
    }
    #test4 - defensive case, outside leetcodes constraints
test4 = { 
        'input': {'nums': [],
        'target': 5,
        },'output': 0
    }
test5 = {
        'input': {'nums': [5,1,1,1],
        'target': 5,
        },'output': 1
    }
test6 = {
        'input': {'nums': [10,1,1] ,
        'target': 10,
        },'output': 1
    }
test7 = {
        'input': {'nums': [1,1,6,1,1] ,
        'target': 6,
        },'output': 1
    }

tests = [test0,test1,test2,test3,test4,test5,test6,test7]

#brute force
def minSubArrayLen(nums,target):
    best = 0
    for i in range(len(nums)):
        for j in range(i,len(nums)+1):
            if sum(nums[i:j]) >= target:
                a = nums[i:j]
                if best == 0:
                    best = len(a)
                else:
                    best = min(best,len(a))     
    return best

#sliding window
def minSubArrayLen2(nums,target):
    best = 0 
    i,j = 0,0
    while j < len(nums) + 1:
        total = sum(nums[i:j]) #changed from sums(nums[i:j]) to reduce time
        if total < target:
            j+=1
        else:
            # changed ,a = nums[i:j]
            if best == 0:
                best = j - i #changed from len(a) to j - i which also gives length
            else:
                best = min(best,j - i)
            i +=1
    return best                    


for i,t in enumerate(tests):
    result = minSubArrayLen2(**t['input'])
    print(i, "PASSED" if result == t["output"] else "FAILED")
