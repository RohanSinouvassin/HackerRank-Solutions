n = int(input())
a = []
while len(a) < n:
    for x in input().split():
        a.append(int(x))
f = None
s = None
for x in a:
    if f is None or x > f:
        s = f
        f = x
    elif x != f and (s is None or x > s):
        s = x
if s is None:
    print(-1)
else:
    print(s)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna