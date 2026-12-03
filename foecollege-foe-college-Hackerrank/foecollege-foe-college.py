a,b,c=int(input()),int(input()),int(input())
if(a<0 or b<0 or c<0):
    print("Input is Invalid")
elif(a==b and b==c):
    print(f"None of the department has got the highest placement")
else:
    h=max(a,b,c)
    print("Highest Placement:")
    if(a==h):
        print("CSE")
    if(b==h):
        print("ECE")
    if(c==h):
        print("MECH")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna