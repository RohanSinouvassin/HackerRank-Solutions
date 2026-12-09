n=int(input())
a=list(map(int,input().split()))
f=0
for x in a:
    if x>=10 and x<=99:
        if x>f:
            f=x
if(f==-0):
    print(f"Roses are not Found")
else:
    print(f"The rose he chose from the box is {f}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna