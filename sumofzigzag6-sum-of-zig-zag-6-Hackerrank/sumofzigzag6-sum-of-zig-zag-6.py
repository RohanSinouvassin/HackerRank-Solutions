r = int(input())
c = int(input())
m = []
for i in range(r):
    line = input()
    row = []
    num = ""
    for ch in line:
        if ch == " ":
            if num != "":
                row.append(int(num))
                num = ""
        elif ch != "\n" and ch != "\r":
            num = num + ch
    if num != "":
        row.append(int(num))
    m.append(row)
s = 0
for i in range(r):
    for j in range(c):
        if i == 0 or i == r - 1 or i + j == c - 1:
            s = s + m[i][j]
print("Sum of Zig-Zag pattern is", s)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna