import math
n = int(input().strip())
num = n + 1
while True:
    root = math.isqrt(num)
    if root * root == num:
        s = str(num)
        if s == s[::-1]:
            print(num)
            break
    num += 1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna