n = int(input())
if n < 1 or n > 9:
  print("Invalid Input")
else:
  s = n * n
  digit = 0
  while s > 0:
    digit += s % 10
    s //= 10
  if digit == n:
    print(f"{n:03d} is a Neon Number.")
  else:
    print(f"{n:04d} is not a Neon Number.")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna