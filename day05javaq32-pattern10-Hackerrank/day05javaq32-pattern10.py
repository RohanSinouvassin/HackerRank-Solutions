n = int(input())
num = 1
for i in range(1, n + 1):
  row = []
  for _ in range(i):
    row.append(f"{num:02d}")
    num += 1
  print(" ".join(row))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna