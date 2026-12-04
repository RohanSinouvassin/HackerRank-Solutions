a, b = int(input()), int(input())
if a < 1 or a > 20 or b < 1 or b > 20:
  print("Invalid Input")
else:
  if a > b:
    a, b = b, a
  fib = [0, 1]
  for i in range(2, b):
    fib.append(fib[i - 1] + fib[i - 2])
  total = 0
  for i in range(a - 1, b):
    total += fib[i]
  print("The Sum of Fibonacci value is", float(total))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna