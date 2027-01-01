# Amazon Dedicated Cloud · SDE I | FastPrep phone screen plan

**Start here** — Set one 45-minute timer. Solve [Longest-Waiting Unique Task](https://www.fastprep.io/problems/amazon-longest-waiting-unique-task) in 10 minutes, then open [the reported follow-up](https://www.fastprep.io/problems/amazon-dynamic-longest-waiting-unique-task) for the remaining 35. Explain what changed, write Python from scratch and test it aloud. FastPrep attributes the pair to a new grad phone screen. The time split is a practice target.

[Amazon’s 2026 Early Career ADC role](https://atoz.amazon/en-us/jobs/job/10529546) includes Denver. The recruiter described 45 minutes of coding and problem-solving and recommended Medium practice. The dates below assume a January 11–15, 2027 interview. If the date changes, keep the order and move the mocks accordingly.

## How the questions were selected

I cross-checked FastPrep’s [Amazon new grad](https://www.fastprep.io/amazon-interview/new-grad) and [phone screen](https://www.fastprep.io/amazon-interview/phone-screen) lists on December 31, 2026. Of 42 questions tagged for both, **23 had a written source note explicitly mentioning a new grad phone screen**. This guide covers all 12 Mediums, 7 Easies and 4 Hards in that group. The 23 are exercises, including follow-ups, and may share an interview report. Some reports cover multiple levels. I found no FastPrep report tying a prompt specifically to Denver ADC.

The dates beside problems are FastPrep’s latest reports across stages and levels. FastPrep supplies missing details such as tie rules and examples. The coaching prompts and schedule below are my practice suggestions.

**How to use the practice links** · Try FastPrep first. A **Match** practices the same core task. A **Related** problem practices a variation or one skill. For each LeetCode Premium problem, open the NeetCode link to practice the same problem. The free LeetCode alternative covers the skill in parentheses. The pairings are for practice and do not represent additional interview reports.

## First pass · 12 Mediums and 3 warm-ups

Check a box once you can write working code, walk through an edge case and explain time and space cost. If you have only three sessions, do January 1–3. Before a mock, keep the editorial and local solutions closed.

### Jan 1 · Start with the reported follow-up

- [ ] **[Longest-Waiting Unique Task](https://www.fastprep.io/problems/amazon-longest-waiting-unique-task)** · Easy · 10 min · Sep 2026  
  Related · [LC 387 · First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) — Return a task ID instead of a character index.  
  Check what to return when all tasks repeat.
- [ ] **[Dynamic Longest-Waiting Unique Task Queries](https://www.fastprep.io/problems/amazon-dynamic-longest-waiting-unique-task)** · Medium · 35 min · Sep 2026  
  Related · [NeetCode · First Unique Number](https://neetcode.io/problems/first-unique-number/question) · [LC 1429](https://leetcode.com/problems/first-unique-number/) (Premium) — FastPrep adds timestamps and queries that can arrive out of order.  
  Free practice · [LC 387 · First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) (static input)  
  Test queries out of order and arrivals that share a timestamp. Explain what changes when requests arrive live.

### Jan 2 · A fresh grid problem

- [ ] **[Fewest Moves to the Island Treasure](https://www.fastprep.io/problems/amazon-treasure-island-shortest-path)** · Medium · 45 min · Dec 2026  
  Related · [LC 1926 · Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) — The destination is a marked treasure instead of any exit.  
  Clarify where you start and how you can move. Test an unreachable goal and a goal at the start. FastPrep reconstructed the grid rules from a Robotics report.

### Jan 3 · State across operations

- [ ] **[LRU Cache for Query Results](https://www.fastprep.io/problems/amazon-lru-query-result-cache)** · Medium · 45 min · Dec 2026  
  Match · [LC 146 · LRU Cache](https://leetcode.com/problems/lru-cache/)  
  Trace an overwrite and an eviction after a read. The reports also mention concurrency and large scans of one-off keys.

### Jan 4 · Two short prompts and a simulation

- [ ] **[One Package for All Products](https://www.fastprep.io/problems/amazon-package-contains-all-products)** · Easy · 10 min · Oct 2026  
  Related · [LC 1899 · Merge Triplets to Form Target Triplet](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/) — Practice comparing three dimensions. FastPrep requires one real package to cover every product.  
  Ask whether items can rotate and whether they must all fit simultaneously.
- [ ] **[Robot Charging Poll](https://www.fastprep.io/problems/amazon-robot-charging-poll)** · Medium · 35 min · Oct 2026  
  Related · [LC 1942 · The Number of the Smallest Unoccupied Chair](https://leetcode.com/problems/the-number-of-the-smallest-unoccupied-chair/) — Both reuse the lowest free slot. FastPrep uses battery thresholds and repeated polls.  
  Check exact threshold values and a charger that becomes free in the same poll. FastPrep chose the tie rules.

### Jan 5 · Two tree representations

- [ ] **[Lowest Common Ancestor in an Inserted BST](https://www.fastprep.io/problems/amazon-bst-lowest-common-ancestor)** · Easy · 15 min · Sep 2026  
  Related · [LC 235 · Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) — Build the BST from insertion order first on FastPrep.  
  Include the case where one input is an ancestor of the other.
- [ ] **[Lowest Common Ancestor in an N-ary Tree](https://www.fastprep.io/problems/amazon-nary-tree-lowest-common-ancestor)** · Medium · 30 min · Nov 2026  
  Related · [NeetCode · Lowest Common Ancestor of a Binary Tree III](https://neetcode.io/problems/lowest-common-ancestor-of-a-binary-tree-iii/question) · [LC 1650](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree-iii/) (Premium) — Follow parent links. FastPrep supplies a parent array for an N-ary tree.  
  Free practice · [LC 236 · Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) (given the root)  
  Explain which assumptions from the first problem still hold when each node can have many children.

### Jan 6 · Building and verifying structures

- [ ] **[Create a Binary Tree from Parent-Child Descriptions](https://www.fastprep.io/problems/amazon-create-binary-tree-from-descriptions)** · Medium · 30 min · Aug 2026  
  Match · [LC 2196 · Create Binary Tree From Descriptions](https://leetcode.com/problems/create-binary-tree-from-descriptions/description/)  
  Test shuffled descriptions where the root appears late.
- [ ] **[Count the Number of Complete Components](https://www.fastprep.io/problems/amazon-count-complete-components)** · Medium · 30 min · Jul 2026  
  Match · [LC 2685 · Count the Number of Complete Components](https://leetcode.com/problems/count-the-number-of-complete-components/)  
  Include an isolated node and a component missing just one edge.

### Jan 7 · Two ways to split a string

- [ ] **[Word Break](https://www.fastprep.io/problems/amazon-word-break)** · Medium · 20 min · Oct 2026  
  Match · [LC 139 · Word Break](https://leetcode.com/problems/word-break/)  
  Try a case in which the longest initial match fails.
- [ ] **[Maximum Move Score](https://www.fastprep.io/problems/amazon-maximum-move-score)** · Medium · 35 min · Aug 2026  
  Related · [LC 2707 · Extra Characters in a String](https://leetcode.com/problems/extra-characters-in-a-string/) — Choose word boundaries, but maximize a score instead of minimizing unmatched characters.  
  Explain how the objective changes when a split earns points. Check overlapping choices.

### Jan 8 · Mock 1

- [ ] **[Open the Lock](https://www.fastprep.io/problems/amazon-open-the-lock)** · Medium · 45 min · Mar 2026  
  Match · [LC 752 · Open the Lock](https://leetcode.com/problems/open-the-lock/)  
  Start cold. Test a blocked starting state and a target that requires wrapping a dial.

### Jan 9 · Mock 2

- [ ] **[Largest Binary-String Subset Within Bit Budgets](https://www.fastprep.io/problems/amazon-binary-strings-bounded-subset)** · Medium · 45 min · Sep 2026  
  Match · [LC 474 · Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes/)  
  Use duplicate strings and a zero budget. Explain how to prevent reusing the same position.

### Jan 10 · Mock 3

- [ ] **[Most Common Three-Website Sequences](https://www.fastprep.io/problems/amazon-most-common-three-website-sequences)** · Medium · 45 min · Aug 2025  
  Related · [NeetCode · Analyze User Website Visit Pattern](https://neetcode.io/problems/analyze-user-website-visit-pattern/question) · [LC 1152](https://leetcode.com/problems/analyze-user-website-visit-pattern/) (Premium) — FastPrep ranks up to three sequences. LeetCode returns the winner.  
  Free practice · [LC 692 · Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) (ranking and tie-breaking only)  
  Clarify whether repeats by one customer count more than once. This older report is useful for practicing event processing.

**For each mock** · Spend 5 minutes clarifying inputs, 5 choosing an approach, 20 coding, 8 testing and 7 explaining trade-offs or handling a change. Record your time to working code, first failing test and one thing to improve. If the screen is tomorrow, swap the last mock for a short retry.

## Extra practice · 4 Easies and 4 Hards

[FastPrep’s Amazon 2026 roundup, entry 22](https://www.fastprep.io/experience/amazon-interviews-2026-5mncogz0kx) describes an SDE I phone interview with the first two prompts below. Use those as a quick warm-up. Leave the Hards until you can complete the Mediums on time.

- [ ] [Valid Parentheses](https://www.fastprep.io/problems/amazon-valid-parentheses) · Easy · Sep 2026 — Warm up with this and Two Sum in one 15-minute session.  
  Match · [LC 20 · Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)
- [ ] [Two Sum](https://www.fastprep.io/problems/amazon-two-sum) · Easy · Nov 2026 — The report mentions a variation without giving its rule. For practice, count all valid index pairs.  
  Match · [LC 1 · Two Sum](https://leetcode.com/problems/two-sum/)
- [ ] [Format CSV Rows as an ASCII Table](https://www.fastprep.io/problems/amazon-format-csv-as-ascii-table) · Easy · Jun 2025 — Ask about quoted fields and empty columns.  
  Related · [LC 68 · Text Justification](https://leetcode.com/problems/text-justification/) — Practice padding strings. FastPrep sets widths per column and keeps the original rows.
- [ ] [Reverse an Array Iteratively](https://www.fastprep.io/problems/amazon-reverse-array-iteratively) · Easy · Jun 2025 — Explain the extra space used by the recursive and iterative versions.  
  Related · [LC 344 · Reverse String](https://leetcode.com/problems/reverse-string/) — Same in-place reversal on an array of characters.
- [ ] [Streaming Top K Frequent Elements](https://www.fastprep.io/problems/amazon-streaming-top-k-frequent-elements) · Hard · Aug 2026 — The report pairs a fixed top-k problem with a stream. Use your [local top-k solution](../../1_Arrays_and_Hashing/347_Too_k_frequent_elements) as a starting point after attempting it.  
  Related · [LC 347 · Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) — LeetCode covers the fixed input. FastPrep asks for results after every arrival.
- [ ] [Concatenated Words](https://www.fastprep.io/problems/amazon-concatenated-words-variant) · Hard · Dec 2026 — Try after Word Break.  
  Match · [LC 472 · Concatenated Words](https://leetcode.com/problems/concatenated-words/)
- [ ] [Minimum Document Padding for GPU Buckets](https://www.fastprep.io/problems/amazon-minimum-document-padding-for-gpu-buckets) · Hard · Apr 2026 — Optional if you want a harder optimization exercise.  
  Related · [LC 1959 · Minimum Total Space Wasted With K Resizing Operations](https://leetcode.com/problems/minimum-total-space-wasted-with-k-resizing-operations/) — Similar padding cost. FastPrep permits reordering and fixes the batch count.
- [ ] [Max Chunks to Make Sorted II](https://www.fastprep.io/problems/amazon-max-chunks-to-make-sorted-ii) · Hard · Mar 2025 — The report leaves the exact partition variant open.  
  Match · [LC 768 · Max Chunks To Make Sorted II](https://leetcode.com/problems/max-chunks-to-make-sorted-ii/)

<details>
<summary>After practice · compare with your own Python files</summary>

| FastPrep exercise | Local reference |
| --- | --- |
| Waiting task queries | [Time-based key-value store](../../4_Binary_search/981_Time_Based_Key_Value_Store.py) for a different kind of timestamp query |
| Island treasure and Open the Lock | [Rotting Oranges](../994_Rotting_Oranges.py) · [Open the Lock](../../10_Graphs/752_Open_the_Lock.py) |
| Query cache | [LRU Cache](../../6_Linked_List.py/146_LRU_cache.py) |
| Tree questions | [BST ancestor](../../7_Trees/235_Lowest_Common_Ancestor_of_a_Binary_Search_Tree.py) |
| Complete components | [Connected components](../../10_Graphs/Number_Of_Connected_Components_In_an_Undirected_Graph) |
| Word Break and Maximum Move Score | [Word Break](../../12_1D_Dynamic_Programming/139_Word_Break.py) · [Extra Characters](../../8_Tries/2707_Extra_Characters_In_a_String.py) |
| Two budgets | [Partition Equal Subset Sum](../../12_1D_Dynamic_Programming/416_Partition_Equal_Subset_Sum.py) · [Last Stone Weight II](../../14_2D_Dynamic_Programing/1049_Last_Stone_Weight_2.py) |
| Short warm-ups | [Valid Parentheses](../../2_Stack/20_Valid_Parentheses) · [Two Sum](../../1_Arrays_and_Hashing/1_Two_Sum.py) |

</details>

<details>
<summary>The other 19 FastPrep matches · optional reference</summary>

These have both tags. The visible source note either describes another stage or leaves the new grad phone connection unclear. Use them for extra practice only.

- [Find Median from Data Stream](https://www.fastprep.io/problems/amazon-find-median-from-data-stream) · Hard  
  Match · [LC 295 · Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/)
- [Meeting Rooms II](https://www.fastprep.io/problems/amazon-meeting-rooms-ii) · Medium  
  Match · [NeetCode · Meeting Rooms II](https://neetcode.io/problems/meeting-schedule-ii/question) · [LC 253](https://leetcode.com/problems/meeting-rooms-ii/) (Premium)  
  Free practice · [LC 2406 · Divide Intervals Into Minimum Number of Groups](https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/description/) (closed intervals, so touching endpoints overlap)
- [Top K Frequent Elements](https://www.fastprep.io/problems/amazon-top-k-frequent-elements) · Medium  
  Match · [LC 347 · Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)
- [Minimum Completion Time for DAG Dependencies](https://www.fastprep.io/problems/amazon-minimum-dag-completion-time) · Medium  
  Match · [LC 2050 · Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/)
- [Merge Intervals](https://www.fastprep.io/problems/amazon-merge-intervals) · Easy  
  Match · [LC 56 · Merge Intervals](https://leetcode.com/problems/merge-intervals/)
- [Count Connected Components](https://www.fastprep.io/problems/amazon-count-connected-components) · Easy  
  Match · [NeetCode · Number of Connected Components in an Undirected Graph](https://neetcode.io/problems/count-connected-components/question) · [LC 323](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) (Premium)  
  Free practice · [LC 547 · Number of Provinces](https://leetcode.com/problems/number-of-provinces/) (adjacency matrix)
- [Merge k Sorted Lists](https://www.fastprep.io/problems/amazon-merge-k-sorted-lists) · Hard  
  Match · [LC 23 · Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)
- [Minimum Time to Spread Through a Grid](https://www.fastprep.io/problems/amazon-rotting-oranges-variation) · Medium  
  Match · [LC 994 · Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)
- [Number of Islands](https://www.fastprep.io/problems/amazon-number-of-islands) · Medium  
  Match · [LC 200 · Number of Islands](https://leetcode.com/problems/number-of-islands/)
- [Reorganize a String](https://www.fastprep.io/problems/amazon-reorganize-string) · Medium  
  Match · [LC 767 · Reorganize String](https://leetcode.com/problems/reorganize-string/)
- [Currency Conversion Rate](https://www.fastprep.io/problems/amazon-currency-conversion-rate) · Medium  
  Related · [LC 399 · Evaluate Division](https://leetcode.com/problems/evaluate-division/) — Convert the amount using the ratio along a path.
- [Trapping Rain Water](https://www.fastprep.io/problems/amazon-trapping-rain-water) · Hard  
  Match · [LC 42 · Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- [Insert, Delete, And Get Random In Constant Time](https://www.fastprep.io/problems/amazon-insert-delete-getrandom-o1) · Medium  
  Match · [LC 380 · Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/)
- [Container With Most Water](https://www.fastprep.io/problems/amazon-container-with-most-water) · Medium  
  Match · [LC 11 · Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
- [Decode an Encoded String](https://www.fastprep.io/problems/amazon-decode-encoded-string) · Medium  
  Match · [LC 394 · Decode String](https://leetcode.com/problems/decode-string/)
- [Unix-Like File Search with Composable Filters](https://www.fastprep.io/problems/amazon-unix-file-search-composable-filters) · Medium  
  Related · [NeetCode · Web Crawler](https://neetcode.io/problems/web-crawler/question) · [LC 1236](https://leetcode.com/problems/web-crawler/) (Premium) — Practice following links without revisiting nodes. FastPrep adds file filters.  
  Free practice · [LC 841 · Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) (reachability without file filters)
- [Package Dependency Order](https://www.fastprep.io/problems/amazon-package-dependency-order) · Medium  
  Related · [LC 210 · Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) — Restrict the order to the target and its dependencies.
- [Koko Eating Bananas](https://www.fastprep.io/problems/amazon-koko-eating-bananas) · Medium  
  Match · [LC 875 · Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)
- [Tree Node Relationship](https://www.fastprep.io/problems/amazon-tree-node-relationship) · Easy  
  Related · [LC 993 · Cousins in Binary Tree](https://leetcode.com/problems/cousins-in-binary-tree/) — FastPrep also asks you to identify siblings in a general tree.

</details>

## Preparing for the ADC team

- **Coding** · Keep the timed Python practice. For a role-specific variation on Course Schedule II, return a safe order to deploy services given their dependencies. Explain how you would detect a cycle and what to do if two services are independent. This is an original drill.
- **Role fit** · Pick one Oracle production defect. Rehearse how you isolated it, what you changed, how you verified the fix and what prevented a recurrence. Use a metric specific to that incident if available.
- **Ask the engineer** · “What’s a recent manual task the team automated, and how did you measure whether it improved reliability?”

## Optional · other Amazon phone screens on FastPrep

These full-time exercises can help you practice operational scenarios. Their source notes do not establish a new grad ADC interview.

- [Course Schedule II](https://www.fastprep.io/problems/amazon-course-schedule-ii) · Try any valid order first, then FastPrep’s smallest-order rule. [Your implementation](../../10_Graphs/210_Course_Schedule_2.py)  
  Related · [LC 210 · Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) — FastPrep asks for the smallest valid order.
- [Evaluate Division](https://www.fastprep.io/problems/amazon-evaluate-division) · Discuss how you would handle repeated lookups at scale. [Your implementation](../../10_Graphs/399_Evaluate_Division.py)  
  Match · [LC 399 · Evaluate Division](https://leetcode.com/problems/evaluate-division/)
- [Environment variable substitution](https://www.fastprep.io/problems/amazon-environment-variable-substitution) · Clarify missing values and nested references.  
  Related · [LC 1807 · Evaluate the Bracket Pairs of a String](https://leetcode.com/problems/evaluate-the-bracket-pairs-of-a-string/) — The placeholder syntax and the missing-key rules differ.

<details>
<summary>Local Course Schedule II debugging exercise</summary>

I ran your file on December 31. The call `findOrder(2, [[1, 0]])` returned `[]`. The only valid answer is `[0, 1]`. Also test a single course with no edges and a two-course cycle. The counter skips nodes that begin in the queue. Check the number of courses actually added to the result when deciding whether a cycle exists.

</details>

### Extra mock · Group accounts by shared attributes

[FastPrep’s AWS Payments report](https://www.fastprep.io/problems/amazon-merge-accounts-by-shared-attribute) describes a full-time phone interview. The following practice version uses original examples and explicit output rules.

Related · [LC 721 · Accounts Merge](https://leetcode.com/problems/accounts-merge/) — FastPrep returns account groups linked by attributes.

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

Compare [LC 721](https://leetcode.com/problems/accounts-merge/) with [your union-find solution](../../10_Graphs/721_Accounts_Merge.py). In that solution each row is one account. Here the same account can appear across many rows. Key your groups by account ID and account for sorting separately.

</details>

**Before the screen** · Redo the two weakest prompts and rehearse your Oracle example. Follow the recruiter’s instructions on GenAI during the interview.

[Earlier mixed-source practice and local links](../Amazon_Additional_Practice.md)
