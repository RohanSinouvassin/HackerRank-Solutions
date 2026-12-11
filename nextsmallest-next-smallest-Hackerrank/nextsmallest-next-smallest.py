a = []
num = ""
for ch in line:
    if ch != " " and ch != "\n" and ch != "\r":
        num = num + ch
    elif num != "":
        a.append(int(num))
        num = ""
if num != "":
    a.append(int(num))

ans = ""
for i in range(n):
    val = -1
    for j in range(i + 1, n):
        if a[j] < a[i]:
            val = a[j]
            break
    if i > 0:
        ans = ans + " " + str(val)
    else:
        ans = str(val)

print(ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna