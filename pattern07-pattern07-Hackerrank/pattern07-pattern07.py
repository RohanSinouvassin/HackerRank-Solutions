n = int(input().strip())
for i in range(1, n + 1):
    line = ""
    for _ in range(n - i):
        line += " "
    for _ in range(i):
        line += "*"
    print(line)
for i in range(n - 1, 0, -1):
    line = ""
    for _ in range(n - i):
        line += " "
    for _ in range(i):
        line += "*"
    print(line)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna