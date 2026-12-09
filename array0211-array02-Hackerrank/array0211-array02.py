n = int(input())
a = []
for _ in range(n):
    num = int(input())
    a.append(num)
print("Reversed array is:")
for i in range(n - 1, -1, -1):
    print(a[i])

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna