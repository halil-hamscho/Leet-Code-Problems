# Amazon SDE Online Assessment Prep

**Target finish:** Wednesday evening, December 9, 2026. One week from the invitation timestamp is Thursday, December 10 at 11:34 a.m. Chicago time. Follow any explicit expiration shown in HackerRank. Reserve at least 2½ uninterrupted hours for the assessment.

## Start here — sliding-window rate limiter

- [ ] **25-minute drill from the candidate report.** Implement `allow(timestamp)` for a limit of **10 accepted requests in any rolling 120 seconds**. For this practice version, assume timestamps arrive in order, entries exactly 120 seconds old expire, and rejected requests do not count. Add separate queues per client if the prompt calls for per-client limits.
- [ ] **Test the cutoff.** Accept the first 10 requests, reject the 11th before any expire, and accept again when the oldest request reaches 120 seconds. Also test a burst crossing a fixed two-minute boundary and a long idle gap.
- **Hint if stuck:** Keep a deque of accepted timestamps. Remove expired entries from the front before checking the quota. For a shorter warm-up, try [933. Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/).
- **Related prompt:** CodinzHub lists an [Amazon Throttling Mechanism](https://codinzhub.com/question/amazon-throttling-mechanism) OA question. The public preview leaves the limits unspecified, so use the 10-in-120 rule above for this drill.

## Monday, December 7

- [ ] Complete both coding questions in the **Demo Test** from the invitation. Practice running tests and locating files in the repository editor.
- [ ] [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) — Prefix sums and a frequency map. Start in [your local practice file](560_Subarray_Sum_Equals_K.py).
- [ ] [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) — Variable-size sliding window.
- [ ] [1011. Capacity to Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) — Binary search on the answer with a greedy feasibility check.

## Tuesday, December 8

- [ ] [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) — Grid traversal and visited-state handling.
- [ ] [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) — Two-index dynamic programming.
- [ ] [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) — Monotonic stack. Try adapting it to find the next smaller value.
- [ ] Do a **60-minute debugging drill** in an unfamiliar repo. Spend 10 minutes reading the README and running the baseline tests, 40 minutes fixing failures, and 10 minutes rerunning the suite and reviewing your changes. [Django rental API](https://bugnik.com/problems/appliance-rental-plans-api/ide) · [Other stacks](https://bugnik.com/problems)
- [ ] Review the [Amazon Leadership Principles](https://www.aboutamazon.com/about-us/leadership-principles). Practice ranking responses to a faulty rollout, a deadline with a known defect, and two teams disagreeing about an API change.

## Wednesday, December 9

- [ ] **40-minute mock:** [3413. Maximum Coins From K Consecutive Bags](https://leetcode.com/problems/maximum-coins-from-k-consecutive-bags/) — Practice reasoning about a fixed-length window over sparse intervals.
- [ ] Review the repository failures that took longest to diagnose. Prepare your photo ID, webcam, single-monitor setup, and a quiet time block.
- [ ] **Optional:** [3806. Maximum Bitwise AND After Increment Operations](https://leetcode.com/problems/maximum-bitwise-and-after-increment-operations/). Skip this first if time is tight.
- [ ] Complete the assessment and verify that you reach the confirmation page.

## Sources

- [Amazon-tagged LeetCode practice CSV](https://github.com/liquidslr/leetcode-company-wise-problems/blob/main/Amazon/1.%20Thirty%20Days.csv)
- [Recent Amazon OA candidate reports](https://www.fastprep.io/experience/amazon-oa-2026-5iyv0doc7n)
- [CodinzHub’s November 21 on-campus report for Maximum Coins From K Consecutive Bags](https://codinzhub.com/question/maximum-coins-from-k-consecutive-bags-amazon-online-assessment-iit-roorkee) — Lists one coding question and one repository task.
- [CodinzHub’s Amazon SDE guide](https://codinzhub.com/blog/guides/amazon/software-engineer) — Also lists a shipping-capacity question and MovieDB notification debugging.
- [HackerRank’s Amazon OA guide](https://candidatesupport.hackerrank.com/articles/1494260168-preparing-for-your-amazon-oa)
