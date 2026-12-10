p = []
while len(p) < 2:
    l = input().strip()
    if l:
        p.extend(l.split())
s = p[0]
g = p[1]
if len(s) == len(g) and g in (s + s):
    print("true")
else:
    print("false")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna