# Day 9 - LeetCode Solutions

Today, I solved 4 LeetCode problems as part of my 100 Days of LeetCode challenge.

## Problems Solved

### 1. Add Strings
- **Concept:** String, Math
- **Approach:** Add the digits of two numeric strings from right to left, keeping track of the carry. Convert individual characters to integers instead of converting the complete strings.
- **Key Learning:** Understanding digit-by-digit addition and carry handling without using direct whole-string integer conversion.

### 2. Add to Array-Form of Integer
- **Concept:** Array, Math
- **Approach:** Add the integer `k` to the number represented by an array of digits, starting from the last digit and handling the carry.
- **Key Learning:** Practicing addition with arrays and processing digits from right to left.

### 3. Add Two Numbers II
- **Concept:** Linked List, Stack, Math
- **Approach:** Store the values of both linked lists in stacks, then pop digits from the stacks to add them from right to left. Build the result by inserting each new node at the beginning.
- **Key Learning:** Using stacks to process forward-order linked lists from the least significant digit.

### 4. Plus One
- **Concept:** Array, Math
- **Approach:** Start from the last digit. Add one, and if a digit becomes 10, set it to 0 and carry one to the previous digit. Add a new leading 1 if every digit was 9.
- **Key Learning:** Understanding carry propagation and handling edge cases such as an array containing only 9s.

## Day 9 Summary

- **Total Problems Solved:** 4
- **Topics Covered:** Strings, Arrays, Linked Lists, Stacks, Math, Carry.

## What I Learned Today

1. Practiced adding numbers digit by digit without converting complete numeric strings.
2. Improved my understanding of carry handling in addition problems.
3. Learned how stacks can help process forward-order linked lists from right to left.
4. Practiced handling edge cases such as different digit lengths and sequences of 9s.

---

**Challenge Progress:** Day 9 / 100 ✅
