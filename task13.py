n = int(input())
segments = []
for _ in range(n):
    start, end = map(int, input().split())
    segments.append((start, end))

segments.sort()

merged = []
current_start, current_end = segments[0]

for start, end in segments[1:]:
    if start <= current_end:
        current_end = max(current_end, end)
    else:
        merged.append((current_start, current_end))
        current_start, current_end = start, end

merged.append((current_start, current_end))

for start, end in merged:
    print(start, end)