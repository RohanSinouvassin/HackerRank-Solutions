amt = int(input())
for d in [2000, 500, 200, 100, 50, 10]:
    n = amt // d
    amt = amt % d
    print(f"{d} Notes: {n}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna