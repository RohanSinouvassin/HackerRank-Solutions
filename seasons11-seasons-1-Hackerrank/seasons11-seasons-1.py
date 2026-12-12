s = input()
num_str = ""
found = 0
for ch in s:
    if found == 1:
        num_str = num_str + ch
    elif ch == ":":
        found = 1
if found == 0:
    num_str = s
m = int(num_str)
if m < 1 or m > 12:
    print("Invalid month")
elif m >= 3 and m <= 5:
    print("Season:Spring")
elif m >= 6 and m <= 8:
    print("Season:Summer")
elif m >= 9 and m <= 11:
    print("Season:Autumn")
else:
    print("Season:Winter")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna