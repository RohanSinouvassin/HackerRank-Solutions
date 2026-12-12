if len(vals) < 3:
    print(-1)
else:
    r = vals[0]
    unit = vals[1]
    n = vals[2]
    arr = vals[3 : 3 + n]

    if n <= 0 or len(arr) == 0:
        print(-1)
    else:
        need = r * unit
        s = 0
        ans = 0
        for i in range(len(arr)):
            s += arr[i]
            if s >= need:
                ans = i + 1
                break

        if ans == 0:
            print(0)
        else:
            print("Amount of food in 1st " + str(ans) + " 
            houses is sufficient for all the rats")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna