a = []
for x in input().split():
    a.append(int(x))
k = int(input())
n = len(a)
out = []
for i in range(n - k + 1):
    m = a[i]
    for j in range(i + 1, i + k):
        if a[j] > m:
            m = a[j]
    out.append(str(m))
ans = ""
for idx in range(len(out)):
    if idx > 0:
        ans += " "
    ans += out[idx]
print(ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna