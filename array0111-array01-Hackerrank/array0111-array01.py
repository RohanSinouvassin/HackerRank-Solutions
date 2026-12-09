n=int(input())
a=[]
for i in range(n):
    a.append(int(input()))
e,o=0,0
for x in a:
    if x%2 == 0:
        e=e+1
    else:
        o=o+1
print(f"Odd: {o}")
print(f"Even: {e}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna