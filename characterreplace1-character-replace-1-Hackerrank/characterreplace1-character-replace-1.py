s = input().strip()
a = input().strip()
b = input().strip()
out = ""
for i in range(len(s)):
    if s[i] == a:
        out = out + b
    elif s[i] == b:
        out = out + a
    else:
        out = out + s[i]
print(out)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna