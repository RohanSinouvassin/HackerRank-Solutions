n = int(input())
ch = ord("A")
for i in range(1, n + 1):
    letters = []
    for _ in range(i):
        letters.append(chr(ch))
        ch += 1
    print(" ".join(letters))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna