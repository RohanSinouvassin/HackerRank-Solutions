n = int(input())
for i in range(1, n + 1):
    for j in range(1, 2 * n):
        if (j == n - i + 1 or j == n + i - 1):
            print("*", end="")
        else:
            print(" ", end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(1, 2 * n):
        if (j == n - i + 1 or j == n + i - 1):
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna