p = input().split()
n = int(p[0])
k = int(p[1])

arr = []
i = 2

while len(arr) < n:
    while i < len(p) and len(arr) < n:
        arr.append(int(p[i]))
        i += 1
    if len(arr) < n:
        p = input().split()
        i = 0

c = 0
for x in arr:
    if x == k:
        c += 1

if c == 0:
    print(-1)
else:
    print(c - 1)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna