# Day 11 - LeetCode Solutions

Today, I solved 4 LeetCode problems as part of my 100 Days of LeetCode challenge.

## Problems Solved

### 1. Squares of a Sorted Array

- **Concept:** Array, Two Pointers, Sorting
- **Approach:** Use two pointers at the beginning and end of the sorted array. Compare the absolute values of both elements, square the larger one, and place it at the end of the result array. Move the corresponding pointer until all positions are filled.
- **Key Learning:** Understanding how two pointers can efficiently create a sorted array of squares without sorting the entire result again.

### 2. Merge Sorted Array

- **Concept:** Array, Two Pointers
- **Approach:** Use three pointers to merge two sorted arrays in-place. Start from the last valid elements of both arrays and place the larger element at the end of `nums1`. Continue moving backwards until all elements from `nums2` are merged.
- **Key Learning:** Learning how to merge two sorted arrays without using extra space and avoiding overwriting existing elements.

### 3. Word Pattern

- **Concept:** String, Hash Map
- **Approach:** Use two dictionaries to maintain a one-to-one mapping between pattern characters and words. Check both forward and reverse mappings to ensure that each character maps to exactly one word and each word maps to exactly one character.
- **Key Learning:** Understanding bijection and using two hash maps to prevent duplicate or conflicting mappings.

### 4. Isomorphic Strings

- **Concept:** String, Hash Map
- **Approach:** Use two dictionaries to maintain character-to-character mappings between two strings. Check both forward and reverse mappings to ensure that each character consistently maps to another character without violating the one-to-one relationship.
- **Key Learning:** Practicing character mapping and understanding how reverse mapping helps detect conflicting relationships between two strings.

## Day 11 Summary

- **Total Problems Solved:** 4
- **Topics Covered:** Arrays, Strings, Two Pointers, Hash Maps, Sorting, In-place Array Manipulation.

## What I Learned Today

1. Improved my understanding of the two-pointer technique for array problems.
2. Learned how to merge sorted arrays efficiently using three pointers.
3. Practiced maintaining one-to-one mappings using Python dictionaries.
4. Understood the concept of bijection in string problems.
5. Learned how forward and reverse hash maps help detect conflicting mappings.
6. Improved my problem-solving skills by recognizing similar patterns across different LeetCode problems.

---

**Challenge Progress:** Day 11 / 100 ✅
