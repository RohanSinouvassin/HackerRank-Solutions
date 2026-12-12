p = input().split()
if len(p) < 2:
    p.append(input().strip())
j = p[0]
s = p[1]
cnt = 0
for st in s:
    for je in j:
        if st == je:
            cnt += 1
            break
print(cnt)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna