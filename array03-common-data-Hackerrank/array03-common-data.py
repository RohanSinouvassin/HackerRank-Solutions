n = int(input().strip())
arr1 = input().strip().split()
arr2 = input().strip().split()

common = []
for x in arr1:
    if x in arr2 and x not in common:
        common.append(x)

if common:
    print("The Common data are " + " ".join(common))
else:
    print("Data Not Found")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna