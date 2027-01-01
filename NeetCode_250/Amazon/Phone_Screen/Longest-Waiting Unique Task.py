"""
The array tasks records task sightings in the order they happened.
A task is still waiting only when its identifier appears exactly once in the whole array.

Among all waiting tasks, return the identifier whose only sighting comes first.
That task has waited the longest. If no task is waiting, return the empty string.

Task identifiers are compared case-sensitively.

"""
from typing import List

class Solution:
    def longestWaitingUniqueTask(self, tasks: List[str]) -> str:
        
