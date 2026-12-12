n = int(input())
if n < 0:
    n = -n
if n == 0:
    print("No Factors")
else:
    out = ""
    for i in range(1, n + 1):
        if n % i == 0:
            if out == "":
                out = str(i)
            else:
                out = out + " " + str(i)
    print(out)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna