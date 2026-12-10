n=int(input())
r,c,t=input(),input(),input()
if(n<5 or n>40):
    print(f"Minimum of 5 and Maximum of 40 tickets")
elif t not in ("k","q"):
    print("Invalid Input")
else:
    if t=="k":
        ra=75
        tc=n*ra
    else:
        ra=150
        tc=n*ra
    if (n>20):
        tc*=0.90
    if c=="y":
        tc*=0.98
    if r=="y":
        rc=50*n
    else:
        rc=0
    tot=tc+rc
    print(f"Ticket cost:{tot:.2f}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna