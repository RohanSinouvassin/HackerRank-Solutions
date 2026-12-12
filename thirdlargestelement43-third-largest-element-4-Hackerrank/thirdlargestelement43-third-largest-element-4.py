n = int(input())
a = []
while len(a) < n:
    for x in input().split():
        a.append(int(x))
f = None
s = None
t = None
for x in a:
    if f is None or x > f:
        t = s
        s = f
        f = x
    elif x != f and (s is None or x > s):
        t = s
        s = x
    elif x != f and x != s and (t is None or x > t):
        t = x
if t is None:
    print(-1)
else:
    print(t)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna