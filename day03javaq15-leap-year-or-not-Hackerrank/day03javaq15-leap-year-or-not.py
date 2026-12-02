n=int(input())
if(n%4==0 and n%100!=0) or (n%400==0):
    print(f"The Given Year {n} is a Leap Year.")
else:
    print(f"The Given Year {n} is Not a Leap Year.")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna