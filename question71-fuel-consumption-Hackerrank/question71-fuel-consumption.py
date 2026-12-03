l,d=int(input()),int(input())
if(l<0 or d<0):
    print("Invalid Input")
else:
    k=(l/d)*100
    m=(d*0.6214)/(l*0.2642)
    print(f"Liters/100KM\n{k:.2f}")
    print(f"Miles/gallons\n{m:.2f}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna