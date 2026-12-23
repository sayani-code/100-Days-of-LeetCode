# LeetCode Practice Notes

## Problems Solved

### 1. Same Tree (LeetCode 100)

**Concept:** Binary Tree, Recursion

**Approach:**
- Check whether both nodes are `None`. If yes, return `True`.
- If only one node is `None`, return `False`.
- Compare the values of both nodes.
- Recursively compare their left and right subtrees.

**Key Learning:**
Two binary trees are the same only when their structures and corresponding node values are identical.

### 2. Symmetric Tree (LeetCode 101)

**Concept:** Binary Tree, Recursion

**Approach:**
- Compare the left and right subtrees as mirror images.
- If both nodes are `None`, return `True`.
- If only one node is `None`, return `False`.
- Check whether their values are equal.
- Compare the outer children and inner children recursively.

**Key Learning:**
A symmetric tree has a mirror-image structure on both sides. Compare opposite-side children instead of children in the same direction.

### 3. Maximum Depth of Binary Tree (LeetCode 104)

**Concept:** Binary Tree, Recursion

**Approach:**
- If the root is `None`, return `0`.
- Calculate the maximum depth of the left subtree.
- Calculate the maximum depth of the right subtree.
- Return `1 + max(left_depth, right_depth)`.

**Key Learning:**
The maximum depth is calculated by finding the deeper subtree and adding one for the current node.

### 4. Minimum Depth of Binary Tree (LeetCode 111)

**Concept:** Binary Tree, Recursion

**Approach:**
- If the root is `None`, return `0`.
- If the left child is missing, calculate the depth using the right subtree.
- If the right child is missing, calculate the depth using the left subtree.
- If both children exist, return `1 + min(left_depth, right_depth)`.

**Key Learning:**
Minimum depth must reach an actual leaf node. A missing child cannot be treated as a leaf node.

---

## Day Summary

Today, I solved four binary tree problems using recursion. I practiced comparing two trees, checking mirror symmetry, and calculating the maximum and minimum depth of a binary tree.

## What I Learned Today

- How to compare two binary trees recursively.
- How to check whether a binary tree is symmetric.
- How to calculate the maximum depth of a binary tree.
- How to calculate the minimum depth while handling missing children correctly.
- How recursion helps solve tree problems by breaking them into smaller subproblems.

## Challenge Progress

- Completed 4 LeetCode problems.
- Improved my understanding of binary tree recursion.
- Practiced handling edge cases involving empty nodes and missing children.
