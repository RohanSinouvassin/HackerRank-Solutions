s = input().strip()
rev = ""
for i in range(len(s) - 1, -1, -1):
    rev = rev + s[i]
if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna