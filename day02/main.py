from enum import IntEnum
from pathlib import Path

Waypoint = IntEnum("Waypoint", [("r", 1), ("o", 2), ("y", 3), ("g", 4), ("b", 5), ("v", 6)])


def get_distance(waypoints: str) -> int:
    des, prev = 0, "r"
    for i in waypoints:
        des += 6 if Waypoint[i] == Waypoint[prev] else (6 - Waypoint[prev] + Waypoint[i] if Waypoint[i] < Waypoint[prev] else Waypoint[i] - Waypoint[prev])

        prev = i
    return des


instructions = Path("input.txt").read_text()
print(f"part 1: {get_distance(instructions)}")
print(f"part 2: {get_distance(''.join([i for s in 'rvbgyo' for i in instructions if i == s]))}")
