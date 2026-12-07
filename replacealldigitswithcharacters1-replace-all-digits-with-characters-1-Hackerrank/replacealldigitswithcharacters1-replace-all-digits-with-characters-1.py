s = input().strip()
ans = []
for i in range(len(s)):
    if i % 2 == 0:
        ans.append(s[i])
    else:
        ans.append(chr(ord(s[i - 1]) + int(s[i])))
print("".join(ans))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna