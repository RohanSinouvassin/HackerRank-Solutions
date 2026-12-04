n = int(input())
for i in range(n):
    spaces = " " * (n - i - 1)
    if i == 0:
        print(f"{spaces}1")
    else:
        letters = ""
        for j in range(2 * i - 1):
            letters += chr(65 + j)
        print(f"{spaces}1{letters}1")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna