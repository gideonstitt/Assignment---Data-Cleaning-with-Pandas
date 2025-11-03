#!/usr/bin/env python
# coding: utf-8

# In[15]:


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


# In[18]:


flights_data = pd.read_csv('flights.csv')
print(flights_data.head(10))
weather_data_pd = pd.read_csv('weather.csv')
weather_data_np = weather_data_pd.to_numpy()


# In[22]:


#Q1
num_flights = len(flights_data[(flights_data["origin"] == "JFK") & (flights_data["dest"] == "SLC")])
print(num_flights)


# In[24]:


#Q2
num_airlines = flights_data.loc[flights_data["dest"] == "SLC", "carrier"].nunique()
print(num_airlines)


# In[26]:


#Q3
avg_arr_delay = flights_data.loc[flights_data["dest"] == "RDU", "arr_delay"].mean()
print(avg_arr_delay)


# In[27]:


#Q4
# Total flights to SEA
total_to_sea = len(flights_data[flights_data["dest"] == "SEA"])

# Flights to SEA from LGA or JFK
nyc_to_sea = len(flights_data[(flights_data["dest"] == "SEA") & (flights_data["origin"].isin(["LGA", "JFK"]))])

# Proportion
proportion = nyc_to_sea / total_to_sea
print(proportion)


# In[29]:


#Q5
flights_data["date"] = flights_data["year"].astype(str) + "/" + flights_data["month"].astype(str) + "/" + flights_data["day"].astype(str)

# Group by date and calculate average departure delay
avg_dep_delay_by_date = flights_data.groupby("date")["dep_delay"].mean().reset_index()

# Find the date with the largest average departure delay
max_delay_row = avg_dep_delay_by_date.loc[avg_dep_delay_by_date["dep_delay"].idxmax()]

# Create a DataFrame slice with the result
result = pd.DataFrame({
    "date": [max_delay_row["date"]],
    "avg_dep_delay": [max_delay_row["dep_delay"]]
})

print(result)


# In[30]:


#Q6
# Group by date and calculate average arrival delay
avg_arr_delay_by_date = flights_data.groupby("date")["arr_delay"].mean().reset_index()

# Find the row with the largest average arrival delay
max_arr_delay_row = avg_arr_delay_by_date.loc[avg_arr_delay_by_date["arr_delay"].idxmax()]

# Create a DataFrame slice with the result
result = pd.DataFrame({
    "date": [max_arr_delay_row["date"]],
    "avg_arr_delay": [max_arr_delay_row["arr_delay"]]
})

print(result)


# In[31]:


#Q7
# Filter flights departing from LGA or JFK
nyc_flights = flights_data[(flights_data["origin"].isin(["LGA", "JFK"])) & (flights_data["year"] == 2013)]

# Calculate speed (distance / airtime). Airtime is in minutes, convert speed to miles per hour (mph)
nyc_flights = nyc_flights.copy()  # to avoid SettingWithCopyWarning
nyc_flights["speed"] = nyc_flights["distance"] / (nyc_flights["air_time"] / 60)

# Find the flight with the maximum speed
fastest_flight = nyc_flights.loc[nyc_flights["speed"].idxmax(), ["tailnum", "speed"]]

# Convert to DataFrame slice
result = fastest_flight.to_frame().T.reset_index(drop=True)

print(result)


# In[32]:


#Q8
weather_data_np.fillna(0, inplace=True)


# In[35]:


#Q9
month_col_idx = weather_data_pd.columns.get_loc("month")
print(month_col_idx)

month_col_idx = 3  

num_feb = np.sum(weather_data_np[:, month_col_idx] == 2)

print(num_feb)


# In[40]:


#Q10
month_idx = weather_data_pd.columns.get_loc("month")
humid_idx = weather_data_pd.columns.get_loc("humid")

feb_humid_values = weather_data_np[weather_data_np[:, month_idx] == 2, humid_idx]
mean_humidity_feb = feb_humid_values.mean()  # or np.mean(feb_humid_values)

print(mean_humidity_feb)


# In[41]:


#Q11
feb_humid_values = weather_data_np[weather_data_np[:, month_idx] == 2, humid_idx]
std_humidity_feb = feb_humid_values.std()  # or np.std(feb_humid_values)

print(std_humidity_feb)


# In[ ]:




