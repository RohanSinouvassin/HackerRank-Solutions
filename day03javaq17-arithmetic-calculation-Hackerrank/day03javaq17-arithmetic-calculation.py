a,b=int(input()),int(input())
c=input()
if(c=='+'):
    ad=a+b
    print(f"Addition of two number is {ad:.1f} ")
elif(c=='-'):
    su=a-b
    print(f"Subtraction of two number is {su:.1f}")
elif(c=='*'):
    mu=a*b
    print(f"Multiplication of two number is {mu:.1f}")
elif(c=='/'):
    di=float(a/b)
    print(f"Division of two number is {di:.1f}")
elif(c=='%'):
    mo=a%b
    print(f"Modulo of two number is {mo:.1f}")
else:
    print(f"Invalid Input")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna