n = int(input())

if n < 0 or n > 9:
    print("Invalid Input")
else:
    square = n * n

    if str(square).endswith(str(n)):
        print(f"The Number {n:.1f} is Automorphic Number")
    else:
        print(f"The Number {n:.1f} is Not Automorphic Number")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna