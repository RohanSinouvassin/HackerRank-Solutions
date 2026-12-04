a = int(input())
b = int(input())
if a <= 0 or b <= 0 or a >= b:
  print("Provide valid input")
else:
  num = a
  while num <= b:
    if num > 1:
      is_prime = True
      for i in range(2, num):
        if num % i == 0:
          is_prime = False
          break
      if is_prime:
        print(num, end=" ")
    num += 1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna