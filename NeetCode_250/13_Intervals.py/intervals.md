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