n = int(input())
t = []
m2 = 1
m3 = 1
for i in range(1, n + 1):
  if i % 2 == 1:
    t.append(str(2 * m2))
    m2 += 1
  else:
    t.append(str(3 * m3))
    m3 += 1
print(f"Number series from 1 to {n} is " + " ".join(t))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna