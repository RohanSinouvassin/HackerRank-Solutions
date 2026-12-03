n=input()
if(n.isalpha()):
    if (n.upper() in 'AEIOU'):
        print(f"The Character {n} is Vowel")
    else:
        print(f"The Character {n} is Consonant")
else:
    print(f"Invalid Input")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna