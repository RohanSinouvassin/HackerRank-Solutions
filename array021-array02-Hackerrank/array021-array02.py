import math
n = int(input())
a = list(map(int, input().split()))
s = []
for x in a:
    if x >= 0 and math.isqrt(x) ** 2 == x:
        s.append(x)
print("The Perfect Square Values are",*s)
print(f"The Number of Perfect Squares are {len(s)}")
print(f"The Sum of Perfect Square is {sum(s)}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna