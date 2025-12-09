'''
You have been provided with ‘leeds-central-air-quality.csv’ which is a file containing air quality data for Leeds from the last few years. There are 4 values – particulate matter (25), particulate matter (10), Ozone and Nitrous Oxide which are all different measures of air quality – which are recorded against the date.
Load this file into a suitable data structure.

From this data, create a line plot of the average of the 4 data points against the date.

For example, for the row:
07/09/2024,68,20,25,5

You would plot a point at (68+20+25+5)/4 = 29.5

The X-axis should be the date, the Y-axis should be the average pollution.
'''

import pandas as pd
import matplotlib.pyplot as plt

#  loading data from the csv file
data = pd.read_csv("leeds-centre-air-quality.csv")

#making sure there are no spaces in column names
clean_columns = []
for i in data.columns:
    clean_columns.append(i.strip().lower())
data.columns = clean_columns

# change the date column into a datetime format so it plots properly
data['date'] = pd.to_datetime(data['date'], dayfirst=True)

# work out the average for the four readings by adding them and dividing by four
data['avg_pollution'] = (data['pm25'] + data['pm10'] + data['o3'] + data['no2']) / 4

# make the graph for date against average pollution
plt.figure(figsize=(10, 5))
plt.plot(data['date'], data['avg_pollution'])

# add labels and the title with my name
plt.xlabel("date")
plt.ylabel("average pollution")
plt.title("leeds air quality average – connor cahill")

plt.tight_layout()
plt.show()
