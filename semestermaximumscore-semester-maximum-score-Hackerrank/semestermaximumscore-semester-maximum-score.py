bad = 0

for i in range(s):
    print("Marks obtained in semester " + str(i + 1) + ":")
    m = -1
    c = 0
    while c < sub[i]:
        for x in input().split():
            if c < sub[i]:
                v = int(x)
                print(v)
                c += 1
                if v < 0 or v > 100:
                    bad = 1
                elif v > m:
                    m = v
    ans.append(m)

if bad:
    print("You have entered invalid mark.")
else:
    for i in range(s):
        print("Maximum mark in " + str(i + 1) + " 
        semester:" + str(ans[i]))
ans = []

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna