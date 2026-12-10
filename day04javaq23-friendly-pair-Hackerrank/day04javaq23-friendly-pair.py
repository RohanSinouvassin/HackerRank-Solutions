a = int(input())
b = int(input())

sum_a = 0
for i in range(1, a + 1):
    if a % i == 0:
        sum_a = sum_a + i

sum_b = 0
for j in range(1, b + 1):
    if b % j == 0:
        sum_b = sum_b + j

if sum_a // a == sum_b // b:
    print(f"The Given Number {a} and {b} are Friendly Pairs.")
else:
    print(f"The Given Number {a} and {b} are Not Friendly Pairs.")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna