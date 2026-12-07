n = int(input())
num = 1
for i in range(n):
    row = []
    for j in range(n):
        row.append(f"{num:02d}")
        num += 1
    print("\t".join(row))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna