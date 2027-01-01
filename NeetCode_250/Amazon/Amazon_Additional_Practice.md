# Additional Amazon practice · Mixed levels and sources

[Current FastPrep plan](Amazon_Phone_Screen_Prep.md) · This is the earlier mixed-source reference. The daily schedule below is superseded.

## How to use the reports

I found no public coding question I could verify for the Denver Dedicated Cloud team. The [Denver discussion](https://www.1point3acres.com/bbs/thread-1145093-1-1.html?ordertype=1) concerns the process. The questions below come from other Amazon teams and levels. The order reflects practice value and coverage, not estimated odds.

- [FastPrep’s Amazon phone screen list](https://www.fastprep.io/amazon-interview/phone-screen) is a good starting point. Read each problem’s **Source note**. For example, the notes for [Number of Islands](https://www.fastprep.io/problems/amazon-number-of-islands) and [Rotting Oranges](https://www.fastprep.io/problems/amazon-rotting-oranges-variation) describe onsite reports even though both pages carry a phone tag.
- **LeetCode Discuss** links below go to first-person accounts. **FastPrep** links go to summaries or reconstructed exercises. Both rely on candidate reports. FastPrep sometimes supplies missing rules, examples and tie-breakers.
- **Practice** links go to LeetCode equivalents or close variants. **Local** links open your existing work. Follow-ups labeled “drill” are added exercises.

## First mock · Group accounts by shared attributes

[FastPrep’s AWS Payments report](https://www.fastprep.io/problems/amazon-merge-accounts-by-shared-attribute) describes a full-time phone interview. The following practice version uses original examples and explicit output rules.

Given pairs of account IDs and attribute IDs, return groups of connected accounts. Two accounts are connected if they share an attribute, directly or through other accounts. Return each account once. Keep singletons. Sort each group and then sort groups by their first ID. Duplicate pairs are valid. Account IDs and attribute IDs are separate namespaces.

```python
def group_accounts(records: list[tuple[str, str]]) -> list[list[str]]:
    ...

assert group_accounts([]) == []
assert group_accounts([("a", "x"), ("a", "x")]) == [["a"]]
assert group_accounts([("a", "b"), ("b", "c")]) == [["a"], ["b"]]
assert group_accounts([
    ("d", "p"), ("c", "y"), ("b", "x"), ("a", "x"), ("b", "y")
]) == [["a", "b", "c"], ["d"]]
```

**Timing** · 0–5 minutes to clarify the output, 5–10 to compare approaches, 10–30 to implement, 30–38 to test, 38–45 to discuss cost and a follow-up.

<details>
<summary>After coding · follow-up drill and review</summary>

If a million accounts share one attribute, how many edges would you create? Explain how to avoid connecting every possible pair. Then suppose records arrive continuously and the caller only asks whether two accounts are connected.

Compare [LC 721](https://leetcode.com/problems/accounts-merge/) with [your union-find solution](../10_Graphs/721_Accounts_Merge.py). In that solution each row is one account. Here the same account can appear across many rows. Key your groups by account ID and account for sorting separately.

</details>

## Daily checklist

Check off a problem when you can implement it from scratch, test an edge case and explain the runtime and extra space. If time is short, prioritize January 1–5 and one unseen mock.

### January 1 · Two short questions and one AWS variant

- [ ] Do the account grouping mock above.
- [ ] Try [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) and [Two Sum](https://leetcode.com/problems/two-sum/) back to back in 15 minutes. [FastPrep’s 2026 roundup, entry 22](https://www.fastprep.io/experience/amazon-interviews-2026-5mncogz0kx) reports both plus an unspecified Two Sum variation in an August SDE I phone interview. **Drill** — count all valid index pairs, including duplicates. [Local brackets](../2_Stack/20_Valid_Parentheses) · [Local pairs](../1_Arrays_and_Hashing/1_Two_Sum.py)

### January 2 · Prefix sums and selection

- [ ] **Subarray Sum Equals K** · A [July 2026 SDE II screen](https://leetcode.com/discuss/post/8457154/amazon-sde-ii-interview-experience-2026-19lzv/) included two or three follow-ups. The author did not give their wording. **Drill** — test three zeros with target zero, then return the longest qualifying length. [Practice 560](https://leetcode.com/problems/subarray-sum-equals-k/) · [Local](560_Subarray_Sum_Equals_K.py)
- [ ] **Return the k largest values** · A [Seattle new grad](https://leetcode.com/discuss/post/1372758/amazon-seattle-sde-new-grad-phone-screen/) reported this after Two Sum in 2021. A [December 2026 new grad](https://leetcode.com/discuss/post/8631970/amazon-new-grad-optimal-approach-verball-p84t/) described a different greedy problem using a size-k heap and withheld the prompt. **Drill** — compare returning k items, the kth largest value and the k most frequent values. [Practice 215](https://leetcode.com/problems/kth-largest-element-in-an-array/) · [Local 215](../11_Heap/215_kth_largest_element_in_array.py) · [Local 347](../1_Arrays_and_Hashing/347_Too_k_frequent_elements)

### January 3 · Dependencies

- [ ] **Course Schedule II** · [FastPrep’s full-time phone report](https://www.fastprep.io/problems/amazon-course-schedule-ii) names the problem. Start with any valid ordering. FastPrep adds a smallest-order requirement for grading. [Practice 210](https://leetcode.com/problems/course-schedule-ii/) · [Local](../10_Graphs/210_Course_Schedule_2.py)
- [ ] **Recipes and supplies** · [FastPrep’s full-time phone report](https://www.fastprep.io/problems/amazon-available-recipes-from-supplies) describes dependencies among recipes. **Drill** — explain why a missing ingredient with no incoming edges is different from a supply. [Practice 2115](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/)

<details>
<summary>Local Course Schedule II debugging exercise</summary>

I ran your file on December 31. The call `findOrder(2, [[1, 0]])` returned `[]`. The only valid answer is `[0, 1]`. Also test a single course with no edges and a two-course cycle. The counter skips nodes that begin in the queue. Check the number of courses actually added to the result when deciding whether a cycle exists.

</details>

### January 4 · Cache operations and repeated queries

- [ ] **LRU query cache** · [FastPrep’s new grad and full-time reports](https://www.fastprep.io/problems/amazon-lru-query-result-cache) mention lookup cost, concurrency and a large scan of one-off keys. A [Seattle candidate](https://leetcode.com/discuss/post/1556048/amazon-phone-screen-sde-2-seattle/) also described explaining LRU verbally. Trace a read followed by eviction and an overwrite at capacity. [Practice 146](https://leetcode.com/problems/lru-cache/) · [Local](../6_Linked_List.py/146_LRU_cache.py)
- [ ] **Evaluate Division** · [FastPrep’s full-time phone report](https://www.fastprep.io/problems/amazon-evaluate-division) includes a follow-up on caching millions of queries. Explain how your approach changes if ratios can be updated. [Practice 399](https://leetcode.com/problems/evaluate-division/) · [Local](../10_Graphs/399_Evaluate_Division.py)

### January 5 · Scheduling and capacity

- [ ] **Task Scheduler** · An [August 2026 SWE II candidate](https://leetcode.com/discuss/post/8454618/swe-ii-amazon-phone-screen-by-anonymous_-41gp/) named LC 621. **Drill** — explain when a task becomes eligible again and how to skip long idle periods. [Practice 621](https://leetcode.com/problems/task-scheduler/) · [Local](../11_Heap/621_Task_Scheduler.py)
- [ ] **Capacity to Ship Packages Within D Days** · [FastPrep’s full-time phone report](https://www.fastprep.io/problems/amazon-capacity-to-ship-packages-within-d-days) names this problem. **Drill** — justify both capacity bounds and why the feasibility test is monotone. [Practice 1011](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) · [Local](../4_Binary_search/1011_Capacity_To_Ship_Packages_within_D_days.py)

### January 6 · Traversals

- [ ] **Treasure Island** · [A Robotics new grad screen](https://www.fastprep.io/problems/amazon-treasure-island-shortest-path) named a treasure search. FastPrep supplied the movement and starting rules. **Drill** — return the shortest route as well as its length. [Local BFS reference](994_Rotting_Oranges.py)
- [ ] **Binary Tree Right Side View** · [FastPrep’s full-time phone report](https://www.fastprep.io/problems/amazon-binary-tree-right-view) names the problem. **Drill** — test a tree where the left subtree extends below the right. [Practice 199](https://leetcode.com/problems/binary-tree-right-side-view/) · [Local](../7_Trees/199_Binary_Tree_right_Side_View.py)

### January 7 · Strings and sorted arrays

- [ ] **Longest Palindromic Substring** · A [Seattle AWS SDE II candidate in 2022](https://leetcode.com/discuss/post/1886178/aws-sde2-seattle-mar-2022-offer/) reported this in the phone round. **Drill** — handle both odd and even lengths and explain the space cost. [Practice 5](https://leetcode.com/problems/longest-palindromic-substring/) · [Local](../12_1D_Dynamic_Programming/5_longest_palindromic_substring.py)
- [ ] **Find K Closest Elements** · [FastPrep’s full-time phone report](https://www.fastprep.io/problems/amazon-k-closest-elements-in-sorted-array) leaves ties unspecified. Ask about ties and output order before solving. [Practice 658](https://leetcode.com/problems/find-k-closest-elements/) · [Local](../5_Sliding_Window.py/658_Find_k_Closets_elements.py)

### January 8–10 · Three timed mocks

Open only the linked prompt for each day. Give yourself 45 minutes. These are FastPrep reconstructions of reported phone tasks, with added rules to make them runnable.

- [ ] **January 8** · [Environment variable substitution](https://www.fastprep.io/problems/amazon-environment-variable-substitution) · Full-time. Clarify missing keys and nested placeholders.
- [ ] **January 9** · [Word windows](https://www.fastprep.io/problems/amazon-word-multiset-window-search) · Full-time. The original matching rule is uncertain. Clarify how duplicates and word order affect a match.
- [ ] **January 10** · [Packet routing](https://www.fastprep.io/problems/amazon-consistent-hash-packet-router) · SDE II stretch. If the interview is the next morning, redo your weakest Medium instead.

**Last review** · Record the first failing input, the missed assumption and the time to working code. Redo only the two weakest prompts. Prepare a short introduction and two stories with measurable results, one about a tight deadline and one about learning from criticism. Follow the recruiter’s instructions on GenAI during the actual interview.
