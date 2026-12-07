parent = input().strip()
ch = input().strip().upper()
if ch == "Y":
    kids = [x.strip() for x in input().strip().split(",") if x.strip()]
    print(f"TOTAL MEMBERS:{1 + len(kids)}")
    print("COMISSION DETAILS")
    print(f"{parent}: {500 * len(kids)} INR")
    for k in kids:
        print(f"{k}: 250 INR")
else:
    print("Total Members: 1")
    print("Comission Details")
    print(f"{parent}: 250 INR")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna