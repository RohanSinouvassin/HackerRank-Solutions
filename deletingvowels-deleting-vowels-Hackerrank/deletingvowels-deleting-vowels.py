s = input().strip()
vowels = "aeiouAEIOU"
result = ""
for i in range(len(s)):
    if s[i] not in vowels:
        result = result + s[i]
print(result)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna