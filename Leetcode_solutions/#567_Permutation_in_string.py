# Problem: Permutation in String
# LeetCode: #567
# Difficulty: Medium
# Approach 1: check every window of length len(s1) by sorting. O(n * m log m) time (with one loop)
# Help: none (brute force written in ~20 min)
# Approach 2: Fixed-size Sliding Window + Frequency Dictionary. O(n + m) time and O(1) space
# Help: first attempt (40 min) had the check before the shrink; a hint fixed the order and the zero-count delete.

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
    for i in range(len(s2) - len(s1) + 1):
        if sorted(s2[i:i + len(s1)]) == sorted(s1):
            return True
    return False
    
#sliding window    
def checkInclusion2(s1, s2):
    if len(s1) > len(s2):                       # s2 is too short to contain a permutation of s1
        return False

    frequency_window = {}                       # letter counts inside the current window of s2
    frequency_s1 = {}                           # target counts (from s1)
    s1len = len(s1)

    for letter in s1:
        frequency_s1[letter] = frequency_s1.get(letter, 0) + 1

    i = 0                                       # left edge of the window
    for j in range(len(s2)):                    # j = right edge
        frequency_window[s2[j]] = frequency_window.get(s2[j], 0) + 1   # 1. add the new letter

        if j - i + 1 > s1len:                   # 2. window too long: drop the oldest letter
            frequency_window[s2[i]] -= 1
            if frequency_window[s2[i]] == 0:
                del frequency_window[s2[i]]     # remove zero counts so dictionary equality works
            i += 1

        if j - i + 1 == s1len:                  # 3. window has the right length: compare the counts
            if frequency_s1 == frequency_window:
                return True
    return False

for i, t in enumerate(tests):
    result = checkInclusion(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED")   

for i, t in enumerate(tests):
    result = checkInclusion2(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED")                  

# Error log:
# Bug: checked the window before shrinking it, so a window of exactly the right length was never checked
# Rule: in a fixed-size window, the order is add, shrink, then check
# Note: dictionary comparison needs zero-count keys deleted 
        
# Signal: "does s2 contain a rearrangement of s1" (fixed-length window + letter counts)
# Pattern: fixed-size sliding window. Order inside each pass is add, shrink, check.
# Trap: delete zero-count keys before comparing dictionaries             
