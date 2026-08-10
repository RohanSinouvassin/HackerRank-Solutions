import sys
import math
from collections import Counter
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return 
    n = int(input_data[0])
    arr = list(map(int, input_data[1:n+1]))
    mean = sum(arr) / n
    arr.sort()
    if n % 2 == 1:
        median = float(arr[n // 2])
    else:
        median = (arr[(n // 2) - 1] + arr[n // 2]) / 2.0
    counts = Counter(arr)
    max_freq = max(counts.values())
    modes = [val for val, freq in counts.items() if freq == max_freq]
    mode = min(modes)
    variance = sum((x - mean) ** 2 for x in arr) / n
    std_dev = math.sqrt(variance)
    margin_of_error = 1.96 * (std_dev / math.sqrt(n))
    ci_lower = mean - margin_of_error
    ci_upper = mean + margin_of_error
    print(f"{mean:.1f}")
    print(f"{median:.1f}")
    print(mode)
    print(f"{std_dev:.1f}")
    print(f"{ci_lower:.1f} {ci_upper:.1f}")

if __name__ == '__main__':
    solve()


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna