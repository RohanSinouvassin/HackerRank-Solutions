r = int(input())
c = int(input())
vals = []
while len(vals) < r * c:
    for x in input().split():
        vals.append(int(x))
ans = 0
k = 0
for i in range(r):
    s = 0
    cnt = 0
    for j in range(c):
        if vals[k] % 2 != 0:
            s += vals[k]
            cnt += 1
        k += 1
    if cnt > 0 and s % 2 == 0:
        ans += 1
print(ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna