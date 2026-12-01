import math
squ=s*s
s,l,b,r,ba,h=int(input()),int(input()),int(input()),int(input()),int(input()),int
(input())
rec=l*b
cir=math.floor((r*r)*math.pi*100)/100
tri=int(1/2*(ba*h))
print(f"Area of Square={squ}")
print(f"Area of Rectangle={rec}")
print(f"Area of Circle={cir:.2f}")
print(f"Area of Triangle={tri}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna