n = int(input())
ids = list(map(int, input().split()))
k = int(input())

count = {}
for uid in ids:
    count[uid] = count.get(uid, 0) + 1

sorted_ids = sorted(count.keys(), key=lambda x: (-count[x], x))

print(' '.join(map(str, sorted_ids[:k])))