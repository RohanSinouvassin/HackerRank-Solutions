s = input().rstrip("\r\n")
valid = (
    len(s) >= 4
    and not s[0].isdigit()
    and " " not in s
    and "/" not in s
    and any(c.isdigit() for c in s)
    and any(c.isupper() for c in s)
)
print("Your Password is Valid" if valid else "Your Password is Invalid")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna