capacity_per_minute = 1000

request_counts = [250, 780, 1250, 1800]

for minute, count in enumerate(request_counts, 1):

    if count <= capacity_per_minute:
        status = "Within capacity"
    else:
        status = "Capacity exceeded"

    print(f"Minute {minute}: {count} requests - {status}")
