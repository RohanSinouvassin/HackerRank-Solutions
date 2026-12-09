n = int(input())
scores = list(map(int, input().split()))
leaders = []
best = scores[n - 1]
leaders.append(best)
for i in range(n - 2, -1, -1):
  if scores[i] >= best:
    best = scores[i]
    leaders.append(best)
leaders.sort()
ans = "The Best Leaders are"
for x in leaders:
  ans = ans + " " + str(x)
print(ans)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna