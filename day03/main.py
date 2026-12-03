from pathlib import Path

trees_map = Path("input.txt").read_text()

lines = trees_map.splitlines()
squares_count = 0
for line_pos, line in enumerate(lines):
    for pos, i in enumerate(line):
        if i != "#":
            continue

        for l2_pos, l2 in enumerate(lines):
            if l2_pos <= line_pos or l2_pos == len(lines) or l2[pos] != "#" or l2_pos - line_pos + pos >= len(lines) or line[l2_pos - line_pos + pos] != "#" or l2[l2_pos - line_pos + pos] != "#":
                continue

            print(f"T1:{line_pos, pos}, T2:{line_pos, l2_pos - line_pos + pos}, T3:{l2_pos, pos}, T4:{l2_pos, l2_pos - line_pos + pos}")
            squares_count += 1


print(squares_count)
