"""Course Schedule — Kahn's topological sort cycle detection."""
from collections import deque


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """Return True iff prerequisite directed graph is acyclic.

    Time: O(V + E), Space: O(V + E)
    """
    indegree = [0] * num_courses
    adj: list[list[int]] = [[] for _ in range(num_courses)]
    for course, pre in prerequisites:
        adj[pre].append(course)
        indegree[course] += 1
    q = deque(i for i in range(num_courses) if indegree[i] == 0)
    completed = 0
    while q:
        node = q.popleft()
        completed += 1
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return completed == num_courses
