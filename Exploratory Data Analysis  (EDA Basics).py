#!/usr/bin/env python
# coding: utf-8

# In[17]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[4]:


df = pd.read_csv("House Price India.csv")


# In[5]:


df.info()


# In[6]:


df.describe()


# In[7]:


df.head()


# In[8]:


df.isnull().sum()


# In[9]:


#Q1. What is the average, median, and standard deviation of house prices?

average_price = df['Price'].mean()
median_price = df['Price'].median()
std_price = df['Price'].std()

print("Average Price:", average_price)
print("Median Price:", median_price)
print("Standard Deviation:", std_price)


#Interpretation
#Average price shows the overall mean house price.
#Median helps understand the central value without outlier influence.
#Standard deviation shows how spread out house prices are.


# In[12]:


#Q2. Which number of bedrooms is most common?
most_common_bedrooms = df['number of bedrooms'].mode()[0]
print(" Most Common Bedrooms:",most_common_bedrooms)


"""Interpretation
The mode represents the bedroom count appearing most frequently.

This helps identify the most demanded house type."""


# In[14]:


#Q3. Check if the price data is skewed.
    
skewness = df['Price'].skew()
print ("skewness:", skewness)


# In[18]:


plt.figure(figsize=(8,5))
sns.histplot(df['Price'], kde=True)
plt.title('Distribution of House Prices')
plt.show()

"""Interpretation
Positive skew means a few houses have extremely high prices.

Negative skew means more values are concentrated at higher prices.

Real estate data is usually positively skewed."""


# In[19]:


#Q4. What is the average price for each number of bedrooms?

average_price_bedrooms = df.groupby('number of bedrooms')['Price'].mean()
print(average_price_bedrooms)
"""
Interpretation
Houses with more bedrooms generally have higher prices.

Helps understand pricing trends based on house size.
"""


# In[20]:


#Q5.  What is the relationship between living area and price? (Use : Area without Basement).
plt.figure(figsize=(8,5))
sns.scatterplot(x=df['living area'], y=df['Price'])
plt.title('Living Area vs Price')
plt.xlabel('Living Area')
plt.ylabel('Price')
plt.show()
"""
Interpretation
Positive correlation indicates larger houses usually cost more.

Strong correlation suggests area strongly affects pricing.
"""


# In[21]:


correlation = df['living area'].corr(df['Price'])
print("Correlation:", correlation)


# In[22]:


#Q6. Identify any anomalies where houses have high prices but low areas.
anomalies = df[
    (df['Price'] > df['Price'].quantile(0.90)) &
    (df['living area'] < df['living area'].quantile(0.25))
]

print(anomalies)

"""Interpretation
These houses may be luxury properties in premium locations.

Could also indicate incorrect or unusual records."""


# In[23]:


#Q7. Compare average price based on number of floors and houses with or without waterfront.

comparison = df.groupby(['number of floors', 'waterfront present'])['Price'].mean()
print(comparison)

"""Interpretation
Waterfront houses usually have higher prices.

Multi-floor houses may also increase property value."""


# In[24]:


#Q8. Identify the minimum and maximum house price. What does this indicate?

min_price = df['Price'].min()
max_price = df['Price'].max()

print("Minimum Price:", min_price)
print("Maximum Price:", max_price)

"""
Interpretation
Minimum price represents affordable properties.

Maximum price represents luxury or premium properties.

Large gaps indicate wide market variation.
"""


# In[27]:


#Q9. Which location (zipcode/area) has the highest average price?

location_price = df.groupby('Postal Code')['Price'].mean().sort_values(ascending=False)
print(location_price.head())

"""
Interpretation
The top zipcode/area represents premium housing locations.

Location is one of the strongest pricing factors.
"""


# In[28]:


#Q10. Write at least 5 insights from your analysis.

"""
Insight 1
House prices are positively skewed because a few houses have extremely high prices.

Insight 2
Larger living areas generally result in higher house prices.

Insight 3
Waterfront properties are significantly more expensive than non-waterfront properties.

Insight 4
Houses with more bedrooms and floors tend to have higher average prices.

Insight 5
Certain zipcodes have much higher average prices, showing the importance of location.

Insight 6
Some anomalies exist where small-area houses have very high prices, likely due to luxury locations.

Insight 7
The dataset shows strong variability in house pricing across different property types.
"""


# In[ ]:




