n = int(input().strip())
for i in range(n):
    line = ""
    for j in range(n):
        if i == j or i + j == n - 1:
            line = line + "*"
        else:
            line = line + " "
    print(line)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna