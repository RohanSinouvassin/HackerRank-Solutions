s = input().strip()
vowels = "AEIOUaeiou"
count = 0
for i in range(len(s)):
    if s[i] in vowels:
        count = count + 1
print(count)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna