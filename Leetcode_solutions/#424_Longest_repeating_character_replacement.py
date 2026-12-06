# Problem: Longest Repeating Character Replacement
# LeetCode: #424
# Difficulty: Medium
# Approach 1: brute force over every substring, O(n^2) time , O(1) space
# Help: hint 1 at 60 min (the rule: changes = length - max count), hint 2 at 75 min (compare changes with k)
# Approach 2: sliding window with a frequency dictionary. O(n) time, O(1) space (26 letters)
# Window rule: (window length - count of the most frequent letter) <= k
# Help: first window version had bugs (i += j, single removal); second needed a small hint
'''
You are given a string s and an integer k. 
You can choose any character of the string and change it to any other uppercase English character.
You can perform this operation at most k times.
Return the length of the longest substring containing the same letter you can get after performing the above operations.
Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
'''

#test cases
test0 = {
    'input' : {
        's' : "ABAB",
        'k' : 2
    },'output': 4
}  
test1 = {
    'input' : {
        's' : "AABABBA",
        'k' : 1
    },'output': 4
}  
test2 = {
    'input' : {
        's' : "BBBABBA",
        'k' : 2
    },'output': 7
}  
test3 = {
    'input' : {
        's' : "BA",
        'k' : 1
    },'output': 2
}  
test4 = {
    'input' : {
        's' : "ABCD",
        'k' : 1
    },'output': 2
}  
test5 = {
    'input' : {
        's' : "A",
        'k' : 0
    },'output': 1
}  
test6 = {
    'input' : {
        's' : "AAAA",
        'k' : 2
    },'output': 4
}  
test7 = {
    'input' : {
        's' : "ABC",
        'k' : 0
    },'output': 1
}  

tests = [test0,test1,test2,test3,test4,test5,test6,test7]

#brute force
def characterReplacement(s, k):
    best = 1                                   # a single letter is always valid
    for i in range(len(s)):                    # start of the substring
        frequency = {}                         # fresh counts for each starting point
        for j in range(i, len(s)):             # grow the substring one letter at a time
            frequency[s[j]] = frequency.get(s[j], 0) + 1
            change = (j - i + 1) - max(frequency.values())    # changes needed for this substring
            if change <= k:                    # within the budget
                best = max(best, j - i + 1)    # keep the longest
    return best              

''' sliding window
Why the window rule works: keep the most frequent letter, change all the others.
The changes needed are (window length - count of the most frequent letter).
If that is <= k, the window can be made one repeated letter.
Zero-count letters stay in the dictionary after shrinking. That is fine, since max() ignores them.'''

def characterReplacement2(s, k):
    best = 1                                   # a single letter is always a valid window
    i = 0                                      # left edge of the window
    frequency = {}                             # letter counts inside the window s[i..j]
    for j in range(len(s)):                    # j = right edge, one new letter per pass
        frequency[s[j]] = frequency.get(s[j], 0) + 1       # add the new letter to the counts
        while (j - i + 1) - max(frequency.values()) > k:   # changes needed = length - most frequent count; too many?
            frequency[s[i]] -= 1               # drop the leftmost letter from the counts
            i += 1                             # shrink: keep going until the window is valid again
        best = max(best, j - i + 1)            # window is valid now, so record its length
    return best            

for i,t in enumerate(tests):
    result = characterReplacement(**t['input'])
    print(i, "PASSED" if result == t["output"] else "FAILED")
    
for i,t in enumerate(tests):
    result = characterReplacement2(**t['input'])
    print(i, "PASSED" if result == t["output"] else "FAILED")

# Signal: longest substring with a "budget" (at most k changes), only letters
# Pattern: sliding window. Window is valid when length - max count <= k
# Shrink with a while loop until valid, then record the best
