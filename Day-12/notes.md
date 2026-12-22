# Day 12 - LeetCode Solutions

Today, I solved 4 LeetCode problems as part of my 100 Days of LeetCode challenge.

## Problems Solved

### 1. Binary Tree Inorder Traversal

- **LeetCode:** 94
- **Concept:** Binary Tree, DFS, Recursion, Stack
- **Approach:** Traverse the binary tree recursively by visiting the left subtree first, then the current node, and finally the right subtree. An iterative approach can also be implemented using a stack.
- **Key Learning:** Understanding inorder traversal and learning how to implement tree traversal using recursion and an explicit stack.

### 2. Binary Tree Preorder Traversal

- **LeetCode:** 144
- **Concept:** Binary Tree, DFS, Recursion, Stack
- **Approach:** Visit the current node first, followed by its left subtree and then its right subtree. The iterative approach uses a stack, pushing the right child before the left child to maintain the correct traversal order.
- **Key Learning:** Understanding preorder traversal and how stack operations can simulate recursive tree traversal.

### 3. Binary Tree Postorder Traversal

- **LeetCode:** 145
- **Concept:** Binary Tree, DFS, Recursion, Stack
- **Approach:** Traverse the left subtree first, followed by the right subtree, and visit the current node last. An iterative approach uses a stack and reverses the collected traversal result.
- **Key Learning:** Understanding postorder traversal and learning how to implement it using both recursion and stacks.

### 4. Validate Binary Search Tree

- **LeetCode:** 98
- **Concept:** Binary Tree, Binary Search Tree, DFS, Recursion
- **Approach:** Use recursive DFS with lower and upper bounds to validate every node. Each node must have a value strictly within its allowed range. The left subtree must contain smaller values, while the right subtree must contain greater values.
- **Key Learning:** Understanding BST properties, range validation, and why checking only the immediate left and right children is insufficient.

## Day 12 Summary

- **Total Problems Solved:** 4
- **Topics Covered:** Binary Trees, Binary Search Trees, DFS, Recursion, Stack, Tree Traversal, Range Validation.

## What I Learned Today

1. Practiced all three fundamental binary tree traversals: Inorder, Preorder, and Postorder.
2. Understood the difference between Root-Left-Right, Left-Root-Right, and Left-Right-Root traversal orders.
3. Learned how to implement tree traversal using both recursion and stacks.
4. Improved my understanding of Depth-First Search (DFS).
5. Learned how to validate a Binary Search Tree using lower and upper bounds.
6. Understood why every node in a BST must satisfy the global ordering constraints, not just its parent's value.

---

**Challenge Progress:** Day 12 / 100 ✅
