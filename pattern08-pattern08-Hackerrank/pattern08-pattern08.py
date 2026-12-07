n = int(input().strip())
mid = (n + 1) // 2
for i in range(1, n + 1):
    line = ""
    if i == mid:
        for _ in range(0):
            line += " "
        line += "+"
        for _ in range(n - 2):
            line += "$"
        line += "+"
    else:
        for _ in range(0):
            line += " "
        line += "+"
        for _ in range(n - 2):
            line += " "
        line += "+"
    print(line)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna