n = int(input())
c = 0
print("Enter a number")
while n != 1:
  print(n)
  if n % 2 == 0:
    n = n // 2
  else:
    n = 3 * n + 1
  c += 1
print(1)
print(f"count:{c}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna