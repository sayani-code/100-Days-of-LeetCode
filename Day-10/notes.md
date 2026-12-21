# Day 10 - LeetCode Solutions

Today, I solved 4 LeetCode problems as part of my 100 Days of LeetCode challenge.

## Problems Solved

### 1. Remove Duplicates from Sorted List

- **Concept:** Linked List, Two Pointers
- **Approach:** Traverse the sorted linked list using a pointer. If the current node and the next node have the same value, skip the duplicate node by updating the current node's next pointer. Otherwise, move to the next node.
- **Key Learning:** Understanding how to remove duplicate nodes from a sorted linked list while keeping one occurrence of each value.

### 2. Remove Duplicates from Sorted List II

- **Concept:** Linked List, Two Pointers
- **Approach:** Use a dummy node to handle cases where duplicate nodes appear at the beginning of the linked list. Traverse the list using two pointers, identify duplicate values, and remove all nodes containing those values.
- **Key Learning:** Learning how to delete all occurrences of duplicate values from a sorted linked list using a dummy node and pointer manipulation.

### 3. Valid Palindrome

- **Concept:** String, Two Pointers
- **Approach:** Use two pointers, one at the beginning and another at the end of the string. Skip non-alphanumeric characters and compare the remaining characters after converting them to lowercase. If all characters match, the string is a palindrome.
- **Key Learning:** Understanding how to validate a palindrome using two pointers without creating an extra filtered string.

### 4. Valid Palindrome II

- **Concept:** String, Two Pointers, Greedy
- **Approach:** Use two pointers to compare characters from both ends. If a mismatch occurs, check two possibilities: skip the left character or skip the right character. If either remaining substring is a palindrome, return true.
- **Key Learning:** Understanding how to handle a single character deletion using the two-pointer technique and checking both possible choices.

## Day 10 Summary

- **Total Problems Solved:** 4
- **Topics Covered:** Linked Lists, Strings, Two Pointers, Greedy, Dummy Node.

## What I Learned Today

1. Practiced removing duplicate nodes from sorted linked lists.
2. Learned the difference between keeping one occurrence of a duplicate value and deleting all occurrences.
3. Improved my understanding of the two-pointer technique for string problems.
4. Learned how to ignore non-alphanumeric characters while checking for palindromes.
5. Understood how to handle at most one character deletion to make a string a palindrome.
6. Practiced using dummy nodes to simplify linked list deletion operations.

---

**Challenge Progress:** Day 10 / 100 ✅
