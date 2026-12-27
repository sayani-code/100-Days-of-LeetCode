# LeetCode Practice Notes

## Problems Solved

### 1. Move Zeroes (LeetCode 283)

**Concept:** Array, Two Pointers

**Approach:**
- Use two pointers, `i` and `j`.
- Iterate through the array using pointer `i`.
- If the current element is not zero, swap it with the element at pointer `j`.
- Increment `j` after placing a non-zero element.
- This moves all zeroes to the end while maintaining the order of non-zero elements.

**Key Learning:**

The two-pointer technique helps modify an array in place without creating another array.

### 2. Reverse String (LeetCode 344)

**Concept:** String, Two Pointers, Slicing

**Approach:**
- Use Python's `reverse()` method to reverse the list in place.
- Alternatively, use `s[::-1]` to create a reversed copy.
- Assign the reversed result back using `s[:]` to modify the original list.

**Key Learning:**

Python provides simple ways to reverse a list. The `reverse()` method modifies the original list, while slicing creates a new reversed sequence.

### 3. Reverse String II (LeetCode 541)

**Concept:** String, Slicing

**Approach:**
- Convert the string into a list of characters.
- Iterate through the string in steps of `2 * k`.
- Reverse the first `k` characters in each `2k` block using slicing.
- Leave the next `k` characters unchanged.
- Join the characters to create the final string.

**Key Learning:**

Slicing with `[::-1]` makes it easy to reverse a selected portion of a string. Using `2 * k` as the loop step helps process each block correctly.

### 4. Reverse Words in a String III (LeetCode 557)

**Concept:** String, Slicing, String Manipulation

**Approach:**
- Use `split()` to separate the sentence into individual words.
- Iterate through each word.
- Reverse each word using `[::-1]`.
- Use `" ".join()` to combine the reversed words into a sentence.

**Key Learning:**

Python's `split()`, slicing, and `join()` methods make string manipulation simple. Each word can be reversed without changing the original word order.

---

## Day Summary

Today, I solved four problems focused on arrays and strings. I practiced the two-pointer technique, reversing strings, and using Python slicing to manipulate individual characters and words.

## What I Learned Today

- How to move zeroes to the end of an array using two pointers.
- How to reverse a list in place using the `reverse()` method.
- How Python slicing works with `start`, `stop`, and `step`.
- How to reverse a complete string using `[::-1]`.
- How to reverse selected parts of a string using slicing.
- How to use `split()` and `join()` for string manipulation.

## Challenge Progress

- Completed 4 LeetCode problems.
- Improved my understanding of array and string manipulation.
- Practiced Python slicing and string methods.
- Learned how to solve different reversing problems using simple Python techniques.
