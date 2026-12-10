n = int(input())
a = []
while len(a) < n:
    for x in input().split():
        a.append(int(x))
        if len(a) == n:
            break
k = int(input().strip())
for i in range(n - k + 1):
    m = a[i]
    for j in range(i, i + k):
        if a[j] > m:
            m = a[j]
    print(m, end=" ")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna