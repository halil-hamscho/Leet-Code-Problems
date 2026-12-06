# Visa Assessment Study Checklist

24 exercises across six days: three coding problems and one SQL or pandas exercise each day.

Check and uncheck the boxes in a Markdown editor that supports interactive task lists. In the source, `[ ]` means incomplete and `[x]` means complete.

## Day 1: Hashing and Array Scans

* [x] [1. Two Sum](https://leetcode.com/problems/two-sum/) — Hash map lookups and duplicate handling
* [x] [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) — Character frequencies and hashable representations
* [x] [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) — Running minimum and a single array scan
* [x] **pandas:** [2880. Select Data](https://leetcode.com/problems/select-data/) — Filtering rows and selecting columns

## Day 2: Windows, Character Counts, and Pointers

* [x] [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) — Sliding window and repeated characters
* [x] [Shortest Prefix Containing Target Characters](#practice-task-shortest-prefix-containing-target-characters) — Character counts, occurrence positions, and repeated queries
* [x] [75. Sort Colors](https://leetcode.com/problems/sort-colors/) — Array partitioning and pointer boundaries
* [x] **SQL:** [175. Combine Two Tables](https://leetcode.com/problems/combine-two-tables/) — LEFT JOIN and preserving unmatched records

## Day 3: Prefix Sums and Simple DP

* [x] [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) — Prefix sums and a frequency map
* [x] [974. Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) — Prefix remainders and matching states
* [x] [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) — Kadane's algorithm and extending versus starting again
* [x] **SQL:** [182. Duplicate Emails](https://leetcode.com/problems/duplicate-emails/) — GROUP BY, COUNT, and HAVING

## Day 4: Stacks, Greedy Reasoning, and Simulation

* [x] [71. Simplify Path](https://leetcode.com/problems/simplify-path/) — Stack and string parsing
* [x] [1963. Minimum Number of Swaps to Make the String Balanced](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced/) — Bracket imbalance and allowed swap operations
* [x] [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) — Matrix simulation and boundary management
* [x] **pandas:** [2883. Drop Missing Data](https://leetcode.com/problems/drop-missing-data/) — Missing values and removing rows based on a specific column

## Day 5: Sorting, Intervals, and Binary Search

* [x] [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) — Sorting and interval overlap
* [x] [15. 3Sum](https://leetcode.com/problems/3sum/) — Sorting, two pointers, and duplicate suppression
* [x] [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) — Binary search on the answer and feasibility checks
* [x] **pandas:** [586. Customer Placing the Largest Number of Orders](https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/) — Grouping, counting, and selecting the largest result

## Day 6: Traversal, Time Boundaries, and Arithmetic

* [x] [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) — BFS or DFS and visited state
* [ ] [539. Minimum Time Difference](https://leetcode.com/problems/minimum-time-difference/) — Time parsing, sorting, and midnight wraparound
* [ ] [Minimum Terms Using Even Powers of Two](#practice-task-minimum-terms-using-even-powers-of-two) — Arithmetic, modulo, and number representation
* [ ] **SQL:** [184. Department Highest Salary](https://leetcode.com/problems/department-highest-salary/) — Maximum within each group, joins or window functions, and ties

## Practice Task: Shortest Prefix Containing Target Characters

This is a practice adaptation of a publicly reported task, not a confirmed question for your assessment.

Given a source string of digits and several target strings, return the shortest prefix length containing enough copies of every digit to construct each target. Characters can be rearranged. Return `-1` for a target that cannot be constructed. Each target is evaluated independently.

Suggested signature: `shortest_prefix_lengths(source: str, targets: list[str]) -> list[int]`

Example: `source = "102120"`, `targets = ["11", "002", "3"]`

Expected result: `[4, 6, -1]`

The second `1` appears at position four, the second `0` appears at position six, and no `3` exists. Prefix length zero is valid for an empty target.

## Practice Task: Minimum Terms Using Even Powers of Two

This is a practice adaptation of a publicly reported task, not a confirmed question for your assessment.

For each positive integer, find the minimum number of terms that sum to it. Exactly one term must be `1`, `2`, or `3`. Every other term must come from `{4, 16, 64, 256, ...}`, meaning powers of two with an even exponent of at least two. Repeated terms are allowed. Return `-1` when no valid representation exists.

Suggested signature: `minimum_terms(nums: list[int]) -> list[int]`

Example: `nums = [3, 8, 14, 23]`

Expected result: `[1, -1, 4, 3]`

`3` uses one term. `8` has no valid representation. `14 = 2 + 4 + 4 + 4`. `23 = 3 + 16 + 4`.

## Study Routine

Attempt each coding problem independently for about 20 to 30 minutes before taking a hint. Budget another 20 to 30 minutes for the SQL or pandas exercise.

For each solution, record the recognition cue, invariant or state, time complexity, space complexity, and important edge cases. The next morning, rewrite the previous day's hardest solution without looking.

Keep the coding problems as the main priority. SQL is useful coverage for the Oracle ERP role; pandas has not been confirmed for this particular assessment.
