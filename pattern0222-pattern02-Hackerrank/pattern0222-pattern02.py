n = int(input())
num = 1
for i in range(n):
    if i == 0 or i == n - 1:
        print("* " * n)
    else:
        print("*", end="")
        for j in range(n - 2):
            print(f" {num}", end="")
            num += 1
        print(" *")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna