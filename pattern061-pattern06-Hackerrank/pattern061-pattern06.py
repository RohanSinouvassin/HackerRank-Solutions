n = int(input().strip())
for i in range(n):
    line = ""
    if i == 0:
        for _ in range(2 * n - 1):
            line += "*"
    elif i == n - 1:
        for _ in range(n - 1):
            line += " "
        line += "*"
    else:
        for _ in range(i):
            line += " "
        line += "*"
        ch = chr(65 + i - 1)
        for _ in range(2 * (n - i) - 3):
            line += ch
        line += "*"
    print(line)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna