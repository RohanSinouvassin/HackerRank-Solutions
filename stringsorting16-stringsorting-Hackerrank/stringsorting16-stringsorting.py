s = input().strip()
ch = list(s)
for i in range(len(ch)):
    for j in range(i + 1, len(ch)):
        if ch[j] < ch[i]:
            ch[i], ch[j] = ch[j], ch[i]

print("The sorted string is " + "".join(ch))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna