# **Guided Lab 386.3.15 - Generating a date range using date_range() function**

# #**Lab Overview:**
#  - In this lab, we will demonstrate several ways of generating a date range using **date_range()** function.  It covers various ways to define the date range, including:

# - **Specifying start and end dates:** This is the most basic way, generating dates between two given points.
# - **Using periods:** Instead of an end date, you can specify the number of periods (dates) to generate.
# - **Exploring frequencies:** The freq parameter allows for flexible date generation, such as daily, weekly, business days, or even custom intervals like every 6 minutes.


# #**Lab Objective:**
#  By the end of this lab, you should be able to:

# - Generate date ranges in Python using date_range().
# - Utilize different frequency options for various scenarios.
# - Apply this knowledge to real-world data analysis tasks, like working with time series data.

# **Syntax**

# ```
# pandas.date_range(start=your_start_time,
#                   end=your_end_time,
#                  freq=your_time_intervals,
#                  periods=None,
#                  freq=None,
#                  tz=None,
#                  normalize=False,
#                  name=None,
#                  closed=None)
# ```

# **Parameters:**

# - **start:** The start date of the date range. Can be a string, datetime, or
# Timestamp object. If not specified, it defaults to None.
# - **end:** The end date of the date range. Can be a string, datetime, or Timestamp object If not specified, it defaults to None.
# - **periods:** The number of periods to generate. If start and end are not provided, periods must be specified. The date range will be generated using equally spaced intervals between the start and end.
# - **freq:** The frequency of the date range. It can be a string or a DateOffset object, specifying the intervals between dates. Common values include ‘D’ for daily, ‘W’ for weekly, ‘M’ for monthly, ‘Y’ for yearly, ME (Month End), and YE(Year End).
# - **tz:** The time zone to be used for the date range.
# - **normalize:** If True, the date range will be normalized to midnight. If False, the date range will include the exactly specified time.
# - **name:** A name to assign to the generated DatetimeIndex.
# - **closed:** Specify which side of the date range interval should be closed (left, right, both, or neither).

# ==============================================**Example 1: By specifying the start and end**=================================================

# Let's generate a range of dates from start to end with a by-default freq.
import pandas as pd

print('-----------------------------------------------By specifying the start and end-----------------------------------------------------')
dateRange = pd.date_range(start = "07-01-2023", end = "07-31-2025")
print(dateRange)

# ==============================================# ## **Example 2: Creating a date range with periods**=========================================

# The following example will generate a pandas DateTimeIndex containing 10 dates evenly spaced between January 1, 2023, and July 31, 2025.
print('-----------------------------------------------Creating a date range with periods-----------------------------------------------------')
datarang_period = pd.date_range(start='01-01-2023', end='07-31-2025', periods=10)
print(datarang_period)

# ==============================================#**Exploring different frequencies**=================================================
# Let's get creative and explore different frequency options. There are a ton of cool ones to use. Pandas actually gives you a ton of flexibility for business use cases as well.
# ==================================### **Example 2.1: By specifying start, end, and freq**=================================================
# In this example, we will generate a range of dates from start to end with a specified freq(date range in 6 minute intervals).

# Let's say you did not want to split your date range by day, but rather by 6 minutes.

# To do this you need to specify your 'freq' parameter and tell pandas to split your start/end times every 6 minutes.

# :
print('-----------------------------------------------By specifying start, end, and freq-----------------------------------------------------')
dateRange = pd.date_range(start = "01-01-2023", end = "07-31-2025", freq ="6min")
print(dateRange)

# **Notice here we specified '6T' for my frequency. 'T' is the offset code for minutes. '6T' means 6-minutes. For a full list of frequency offsets check out the [pandas documentation](https://pandas.pydata.org/pandas-docs/stable/user_guide/timeseries.html#offset-aliases).**

# ==================================###### **Example 2.2: Business Day 'B':**=================================================

# **Notice how the weekends are taken out of the date range below**

print('-----------------------------------------------Business Day :-----------------------------------------------------')
business_day = pd.date_range(start = "01-01-2023", end = "07-31-2025", freq='B')
print(business_day)

# ==================================### **Example 2.3: Weekly 'W' - Cutting your date range into weeks**=====================================
print('-----------------------------------------------Cutting your date range into weeks :-----------------------------------------------------')
weeks = pd.date_range(start = "01-01-2023", end = "07-31-2025", freq='W')
print(weeks)

# ==================================### **Example 2.4: By specifying start, periods, and freq**=====================================

# The following example will generate a range of dates from the start with a fixed number of periods and with the specified freq.

import numpy as np

print('-----------------------------------------------By specifying start, periods, and freq :----------------------------------------')
dateRange = pd.date_range(start ="01-01-2023", periods=6, freq ="2ME")
print(dateRange)

# ==================================## **Example 3: By specifying start, periods and tz**=================================================
# This will generate a range of dates from the start with a fixed number of periods and with the specified timezone tz.

print('-----------------------------------------------By specifying start, periods and tz :----------------------------------------')
dateRange = pd.date_range(start ="01-01-2023", periods=6, tz="Asia/Tokyo")
print(dateRange)

# ==================================# **Real - World Example - Representing Stock prices over a specified period.**===============================
# DataFrame representing stock prices over a specific period. You can use date_range() to generate a range of dates and build a DataFrame with random stock prices for each date.

# Set a specific start date and number of periods (days)
start_date = '2023-01-01'
num_days = 30

# Generate a date range
date_range = pd.date_range(start=start_date, periods=num_days, freq='D')

# Simulate stock prices for each date
np.random.seed(42)
stock_prices = np.random.normal(loc=100, scale=5, size=num_days).round(2)

# Create a DataFrame
stock_df = pd.DataFrame({'Date': date_range, 'StockPrice': stock_prices})

# Display the DataFrame
print(stock_df)

# ==================================# #**Example 4: The pandas.Timestamp() function**===============================
# ==================================**4.1: Creating Pandas Timestamps: From Strings to Datetime Objects**===============================


# In this example, we will demonstrate how to create Pandas Timestamp objects from both a string representation and a datetime.datetime object, showcasing pandas' flexibility in parsing time-related data.

import datetime

# 1. Creating a Timestamp from a string
#    pandas is quite flexible in parsing various string formats.
timestamp_str = pd.Timestamp('2023-01-15 10:30:00')
print(f"Timestamp from string: {timestamp_str}")
print(f"Type of timestamp_str: {type(timestamp_str)}\n")

# 2. Creating a Timestamp from a datetime.datetime object
dt_object = datetime.datetime(2024, 7, 21, 14, 45, 10)
timestamp_dt = pd.Timestamp(dt_object)
print(f"Timestamp from datetime object: {timestamp_dt}")
print(f"Type of timestamp_dt: {type(timestamp_dt)}\n")

# ==================================**4.2: Accessing Timestamp Components and Attributes**===============================
# - In this example, we will create a Pandas Timestamp object by specifying individual date and time components like year, month, and day. We'll then demonstrate how to access various attributes of this Timestamp object, such as its year, month, day of the week, and more.


# 3. Creating a Timestamp with specific components (year, month, day, hour, minute, second)
#    You can pass individual components as keyword arguments.
timestamp_components = pd.Timestamp(year=2025, month=3, day=1, hour=9, minute=0, second=0)
print(f"Timestamp from components: {timestamp_components}")
print(f"Type of timestamp_components: {type(timestamp_components)}\n")

# 4. Accessing attributes of a Timestamp object
print(f"Year: {timestamp_components.year}")
print(f"Month: {timestamp_components.month}")
print(f"Day: {timestamp_components.day}")
print(f"Hour: {timestamp_components.hour}")
print(f"Minute: {timestamp_components.minute}")
print(f"Second: {timestamp_components.second}")
print(f"Day of week (0=Monday, 6=Sunday): {timestamp_components.dayofweek}")
print(f"Name of the day: {timestamp_components.day_name()}")
print(f"Is it a leap year?: {timestamp_components.is_leap_year}\n")

# 5. Creating a Timestamp with timezone information
#    Timestamps can also handle timezone awareness.
timestamp_tz = pd.Timestamp('2023-01-15 10:30:00', tz='America/New_York')
print(f"Timestamp with timezone: {timestamp_tz}")
print(f"Timezone: {timestamp_tz.tz}\n")

# 6. Converting a Timestamp to a different timezone
timestamp_tz_utc = timestamp_tz.tz_convert('UTC')
print(f"Timestamp converted to UTC: {timestamp_tz_utc}")