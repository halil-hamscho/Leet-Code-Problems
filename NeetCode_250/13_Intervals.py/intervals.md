        1 2 3 4 5 6 7
A:[1,5] *-------*
B:[3,7]     *-------*

3 Questions
1. Do they overlap? Yes
2. Intersection: [3, 5]
3. Merged: [1, 7]

Recognition:

    - "What ranges are covered?"
    - "How many rooms do I need?"
    - " Can I attend every meeting?"

def merged(intervals):
    merged = []

    for start, end in sorted(intervals):
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    return merged

Sweep Line 

processes positions from left to right and updates what matters as it moves

    1851. Minimum Interval to Include Each Query
        - process queries from smallest to largest
        - add intervals when their start is at or before the current
    
    Sweep helps you reuse work

    Similar to sliding window where
        - 2 pointers mark a contiguous slice of an array moving left pointer removes the oldest item
        in the window

In sweep line, one query position moves to the right
    Intervals enter when you reach their start and expire according to their own end

    Sliding window loses items from one edge. In this problem, intervals can expire in a different order than they enter