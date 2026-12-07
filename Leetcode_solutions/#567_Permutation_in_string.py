# Problem: Permutation in String
# LeetCode: #567
# Difficulty: Medium
# Approach 1: brute force over every window of length len(s1) using sorted
# Help: none so far

'''
Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.
In other words, return true if one of s1's permutations is the substring of s2.
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
'''

#test cases
test0 = {
    'input' : {
        's1': "ab",
        's2' : "eidbaooo"
    }, 'output' : True
}
test1 = {
    'input' : {
        's1': "ab",
        's2' : "eidboaoo"
    }, 'output' : False
}
test2 = {
    'input' : {
        's1': "ba",
        's2' : "eissbooa"
    }, 'output' : False
}
test3 = {
    'input' : {
        's1': "a",
        's2' : "a"
    }, 'output' : True
}
test4 = {
    'input' : {
        's1': "a",
        's2' : "b"
    }, 'output' : False
}
test5 = {
    'input' : {
        's1': "abc",
        's2' : "ab"
    }, 'output' : False
}
test6 = {
    'input' : {
        's1': "ab",
        's2' : "ba"
    }, 'output' : True
}
test7 = {
    'input' : {
        's1': "aab",
        's2' : "abaa"
    }, 'output' : True
}
test8 = {
    'input' : {
        's1': "aa",
        's2' : "aba"
    }, 'output' : False
}

tests = [test0,test1,test2,test3,test4,test5,test6,test7,test8]

#brute force using sorted
def checkInclusion(s1,s2):
    for i in range(len(s2)):
        for j in range(i,len(s2)):
            length =  j - i + 1
            if length == len(s1):
                sub = s2[i:j + 1]
                if sorted(sub) == sorted(s1):
                    return True      
    return False

for i, t in enumerate(tests):
    result = checkInclusion(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED")                  

