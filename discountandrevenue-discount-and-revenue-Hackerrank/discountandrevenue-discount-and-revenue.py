p,q=int(input()),int(input())
r=p*q
if(r>=5000):
    d=(r*10)/100
    r=r-d
    print(f"The discount is Rs.{d:.2f}")
else:
    print(f"The net revenue is Rs.{r:.2f}")
    d=0
    print(f"The discount is Rs.{d}")
    print(f"The net revenue is Rs.{r:.2f}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna