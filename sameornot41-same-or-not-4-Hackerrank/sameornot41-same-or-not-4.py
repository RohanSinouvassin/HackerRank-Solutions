n = int(input())
a = []
while len(a) < n:
    for x in input().split():
        a.append(int(x))
e = 0
o = 0
for x in a:
    if x % 2 == 0:
        e = 1
    else:
        o = 1
if e == 1 and o == 1:
    print("Mixed")
elif e == 1:
    print("Even")
else:
    print("Odd")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna