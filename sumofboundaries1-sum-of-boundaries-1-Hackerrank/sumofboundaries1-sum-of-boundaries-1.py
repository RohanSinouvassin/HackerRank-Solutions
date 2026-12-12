r = int(input())
c = int(input())
a = []
while len(a) < r * c:
    for x in input().split():
        a.append(int(x))
s = 0
idx = 0
for i in range(r):
    for j in range(c):
        if i == 0 or i == r - 1 or j == 0 or j == c - 1:
            s += a[idx]
        idx += 1
print("Sum of boundary is", s)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna