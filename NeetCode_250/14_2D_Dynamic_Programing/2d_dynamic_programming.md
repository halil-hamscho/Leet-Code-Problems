2 DP: 
    dp[i][j]
    matrix representation
    O(n x m) possible states
    O(m) optimized space
    (i, j) memoized key

State: What does dp[i][j] represent?
Decisions: What choices can I make from this state?
Recurrence: How can I combine previously solved subproblems?
Base Cases: What are the smallest problems I already know the answer to?
Computation Order: Which states must be calculated before the current state?

Longest Common Subsequence (LCS)

- Given two strings s1 and s2, find the length of the longest common subsequence between 2 strings

recursively
    2 pointers initialized at 0
    out of bounds: return 0
    match, count and advance 
    not match
        dfs(i + 1, j)
        dfs(i, j + 1)