from datetime import datetime

# Define the Unix Epoch
epoch = datetime(1970, 1, 1)

# Get the current date and time
now = datetime.now()

# Calculate the difference in seconds
difference = (now - epoch).total_seconds()

# Format the time with decimal precision and scientific notation
print(f"Seconds since January 1, 1970: {difference:,.4f} or {difference:.2e} in scientific notation")

print(now.strftime("%b %d %Y"))
