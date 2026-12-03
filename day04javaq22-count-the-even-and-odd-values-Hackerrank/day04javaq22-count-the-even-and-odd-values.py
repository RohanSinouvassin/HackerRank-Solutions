a,b=int(input()),int(input())
if(a<1 or a>100 or b<1 or b>100):
    print("Invalid Input") 
else:
    e=0
    o=0
    for i in range(a,b+1):
        if(i%2==0):
            e+=i
        else:
            o+=i
    print(f"The Even Sum value is {e:.2f}")
    print(f"The Odd Sum value is {o:.2f}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna