s = input().strip()
has_space = False
for i in range(len(s)):
    if s[i] == " ":
        has_space = True
        break
if has_space:
    print("Invalid Username")
else:
    print("Valid Username")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna