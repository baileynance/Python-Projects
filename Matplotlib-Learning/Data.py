import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Create a simple plot
# plt.plot()

# Show plot on screen
# plt.show()

# --------------------------------------------------

# Adding data directly into plot
# plt.plot([1, 2, 3, 4])

# Adding data into arrays and then plotting
# x = [1, 2, 3, 4]
# y = [11, 22, 33, 44]
# plt.plot(x, y)

# ---------------------------------------------------

# Creat a figure and save to fig variable
# fig = plt.figure()
# # Add an axes subplot and save to ax variable
# ax = fig.add_subplot()

# Setup plot
# fig, ax = plt.subplots(figsize=(10, 10))
# # Plot data
# ax.plot(x, y)
# # Custimize plot information
# ax.set(title="Simple Plot", xlabel="x-axis", ylabel="y-axis")

# ---------------------------------------------------

# Creating an array of data
# x = np.linspace(0, 10, 100)
# x[:10]

### Line Plot ###
# fig, ax = plt.subplots()
# ax.plot(x, x**2)

### Scatter Plot ###
# fig, ax = plt.subplots()
# ax.scatter(x, np.exp(x))
# Changing exp for sin to make a different scatter
# fig, ax = plt.subplots()
# ax.scatter(x, np.sin(x))

### Bar Plot ###
# You can make plots from a dictionary
# nut_butter_prices = {"Almond butter": 10,
#                      "Peanut butter": 8,
#                      "Cashew butter": 12}
# Vertical bar plot
# fig, ax = plt.subplots()
# ax.bar(nut_butter_prices.keys(), nut_butter_prices.values())
# ax.set(title="Dan's Nut Butter Store", ylabel="Price ($)");
# Horizontal bar plot
# fig, ax = plt.subplots()
# ax.barh(list(nut_butter_prices.keys()), list(nut_butter_prices.values()));

### Histogram Plot ###
# x = np.random.randn(1000)
# fig, ax = plt.subplots()
# ax.hist(x)

# ---------------------------------------------------

# x = np.random.randn(1000)
# Creating 4 subplots by name. 2 columns * 2 rows = 4 subplpts
# fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(nrows=2, ncols=2, figsize=(10, 5))
# ax1.plot(x, x/2)
# ax2.scatter(np.random.random(10), np.random.random(10))
# ax3.plot(x, x*2)
# ax4.hist(x)

# Creating 4 subplots by defining position in plot line
# fig, ax = plt.subplots(nrows=2, ncols=2, figsize=(10, 5))
# ax[0, 0].plot(x, x/2)
# ax[0, 1].scatter(np.random.random(10), np.random.random(10))
# ax[1, 0].plot(x, x*2)
# ax[1, 1].hist(x)

# ---------------------------------------------------

# Importing data from csv file using pandas
#df = pd.read_csv("./products-1000.csv")
# fig, ax = plt.subplots()
# ax.hist(df["Price"])

plt.show()

