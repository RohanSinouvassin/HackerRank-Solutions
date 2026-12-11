num = ""
    elif ch != "\n" and ch != "\r":
        num = num + ch
if num != "":
    a.append(int(num))
for i in range(0, n, k):
    l = i
    r = i + k - 1
    if r >= n:
        r = n - 1
    while l < r:
        t = a[l]
        a[l] = a[r]
        a[r] = t
        l = l + 1
            a.append(int(num))
        if num != "":
    if ch == " ":
for ch in line:
num = ""
a = []
k = int(input())
line = input()
n = int(input())
        r = r - 1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna