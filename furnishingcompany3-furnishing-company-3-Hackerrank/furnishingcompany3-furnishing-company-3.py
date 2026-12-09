s = input().strip()
l = int(input().strip())
best = 0

for i in range(0, len(s), l):
    cnt = s[i : i + l].count("a")
    if cnt > best:
        best = cnt

if best == 2:
    out = f"{best:02d}"
elif best == 3:
    out = f"{best:03d}"
else:
    out = f"{best:02d}"

print(f"The Maximum number of a's is {out}...")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna