# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 4
# Question: 4.3

import numpy as np

rng = np.random.default_rng(42)
values = rng.integers(100, 1001, size=120).astype(float)
sales = values.reshape(30, 4)
sales[2, 0] = -1
sales[8, 2] = np.nan

# Exclude invalid readings when finding each store's replacement value.
masked = np.ma.masked_invalid(np.ma.masked_less(sales, 0))
medians = np.ma.median(masked, axis=0)
sales = np.where(masked.mask, medians.data, sales)
periods = sales.reshape(3, 10, 4)
np.set_printoptions(precision=2)
print("Second ten-day period:", periods[1])
print("Store 2, first week:", sales[:7, 1])

for label, axis, winner in [("Day", 1, "Best store"), ("Store", 0, "Best day")]:
    print(label, "totals:", sales.sum(axis=axis))
    print("Means:", sales.mean(axis=axis))
    print("Standard deviations:", sales.std(axis=axis))
    print(winner, sales.argmax(axis=axis) + 1)

threshold = np.percentile(sales, 90)
print("Sales above the 90th percentile:", sales[sales > threshold])
shares = sales / sales.sum(axis=1, keepdims=True) * 100
print("Daily store shares (%):", shares)
