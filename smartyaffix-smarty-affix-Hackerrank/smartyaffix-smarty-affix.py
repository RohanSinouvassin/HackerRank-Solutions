m = int(input())
n = int(input())
w = len(str(n))
for x in range(m, n + 1):
  print(str(x).zfill(w), end=" ")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna