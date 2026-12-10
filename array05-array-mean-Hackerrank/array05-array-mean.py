n = int(input())
a = []
while len(a) < n:
    for x in input().split():
        a.append(int(x))
        if len(a) == n:
            break
m = sum(a) / n
print(f"Mean:{m:.2f}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna