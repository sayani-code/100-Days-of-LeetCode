# LeetCode Practice Notes - Day 18
## Problems Solved

### 1. Reverse Words in a String (LeetCode 151)

**Concept:** String, Slicing

**Approach:**
- Use `split()` to separate the sentence into words and remove extra spaces.
- Reverse the order of the words using `[::-1]`.
- Use `" ".join()` to combine the words with a single space.

**Key Learning:**

Python slicing can reverse the order of words in a list. The `split()` and `join()` methods make it easy to clean up and rebuild a sentence.

### 2. String Compression (LeetCode 443)

**Concept:** String, Two Pointers

**Approach:**
- Use a read pointer to go through the characters.
- Count how many times each consecutive character appears.
- Write the character at the current write position.
- If the count is greater than one, write each digit of the count.
- Return the number of characters written.

**Key Learning:**

Two pointers allow string compression in place. The read pointer checks groups of repeated characters, while the write pointer stores the compressed result.

### 3. Reverse Vowels of a String (LeetCode 345)

**Concept:** String, Two Pointers

**Approach:**
- Convert the string into a list of characters.
- Use two pointers, one at the beginning and one at the end.
- Move the left pointer until it finds a vowel.
- Move the right pointer until it finds a vowel.
- Swap the two vowels and move both pointers inward.
- Join the characters and return the result.

**Key Learning:**

The two-pointer technique can reverse only selected characters while keeping all other characters in their original positions.

### 4. Can Place Flowers (LeetCode 605)

**Concept:** Array, Greedy

**Approach:**
- Iterate through each position in the flowerbed.
- Check whether the current position is empty.
- Check whether the left and right neighbouring positions are empty or outside the array.
- If all conditions are satisfied, plant a flower and decrease `n`.
- Return `True` if all required flowers can be planted; otherwise, return `False`.

**Key Learning:**

A greedy approach works by planting a flower at the earliest valid position. Checking both neighbours prevents adjacent flowers.

---

## Day Summary

Today, I solved four LeetCode problems focused on strings and arrays. I practiced reversing word order, compressing repeated characters, reversing vowels with two pointers, and using a greedy approach to place flowers.

## What I Learned Today

- How to reverse the order of words using Python slicing.
- How to use `split()` and `join()` for string manipulation.
- How to compress consecutive repeated characters using two pointers.
- How to reverse only vowels using the two-pointer technique.
- How to check neighbouring elements in an array.
- How a greedy approach can make locally valid choices to solve an array problem.

## Challenge Progress

- Completed 4 LeetCode problems.
- Improved my understanding of string manipulation and array traversal.
- Practiced two-pointer and greedy techniques.
- Learned to handle edge cases while working with strings and arrays.
