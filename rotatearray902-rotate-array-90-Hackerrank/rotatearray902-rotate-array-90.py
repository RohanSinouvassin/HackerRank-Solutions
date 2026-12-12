n = int(input())
a = []
while len(a) < n:
    for x in input().split():
        a.append(int(x))
k = int(input())
k = k % n
res = []
for i in range(n - k, n):
    res.append(a[i])
for i in range(0, n - k):
    res.append(a[i])
out = ""
for idx in range(n):
    if idx > 0:
        out += " "
    out += str(res[idx])

print(out)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna