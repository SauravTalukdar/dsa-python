# Problem: Longest Substring Without Repeating Characters
# LeetCode: #3
# Difficulty: Medium
# Approach 1: check every substring for repeats. O(n^3) time
# Approach 2: sliding window with a set that always holds exactly the characters in the window. O(n) time

'''Given a string s, find the length of the longest substring without duplicate characters.'''

#test cases
test0 = {
    "input" : { "s" : "abcabcbb"},
    "output" : 3
}

test1 = {
    "input" : { "s" : "bbbbb"},
    "output" : 1
}
test2 = {
    "input" : { "s" :  "pwwkew"},
    "output" : 3
}

test3 = {
    "input" : { "s" : ""},
    "output" : 0
}

test4 = {
    "input" : { "s" : " "},
    "output" : 1
}

test5 = {
    "input" : { "s" : "12334"},
    "output" : 3
}

tests = [test0,test1,test2,test3,test4,test5]

#brute force
def brute(s):
    best = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j+1]
            if len(set(sub)) == len(sub):    # no repeated character
                best = max(best, len(sub))
    return best

#sliding window
def lengthOfLongestSubstring(s):
    seen = set() # characters currently in the window s[i..j]
    best = 0  # longest valid window so far (0 for an empty string)
    i = 0 # left edge of the window
    for j in range(len(s)):  # j = right edge, moves forward one character per pass
        while s[j] in seen:  # new character is already in the window, so shrink from the left
            seen.remove(s[i])   # drop the leftmost character
            i+=1  # keep dropping until the repeat is gone
        seen.add(s[j]) # now the new character fits, so add it
        best = max(best,j - i + 1)  # window length is right - left + 1
    return best

for i, t in enumerate(tests):
    result = lengthOfLongestSubstring(**t["input"])
    print(i, "PASSED" if result == t["output"] else "FAILED")

#Error log:
# Bug: changed/never changed the pointer in a while loop (j was never incremented), which caused a crash
# Bug: wrote j - 1 + 1 for the window length instead of j - i + 1
# Rule: for a window, length is right - left + 1, and the set must always match the window

