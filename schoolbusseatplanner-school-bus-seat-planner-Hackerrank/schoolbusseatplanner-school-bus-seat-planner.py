s,c=map(int,input().split())
if s%c == 0:
    b=s//c
    se=0
else:
    b=(s//c)+1
    se=c-(s%c)
print(f"Total buses needed: {b}")
print(f"Seats left in last bus: {se}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna