def format_speed(speed):

    units = ["B/s", "KB/s", "MB/s", "GB/s"]

    index = 0

    while speed >= 1024 and index < len(units) - 1:
        speed /= 1024
        index += 1

    return f"{speed:.2f}{units[index]}"
