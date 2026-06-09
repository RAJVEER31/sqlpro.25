#Check the quantitative and categorical features of the given dataset
#Check if any null values are present in the dataset
#Handle missing values if any
#Find the mean, median, mode values of the feature User Rating
#Find the mean, median, mode values of the feature Price
#Find the mean, median, mode values of the feature Reviews
import pandas as pd
import numpy as np
import statistics as st
#Read the dataset
data = pd.read_csv('Bestsellers with categories.csv')
#Check the quantitative and categorical features of the given dataset
print(data.dtypes)
#Check if any null values are present in the dataset
print(data.isnull().sum())
#Handle missing values if any
#Since there are no null values in the dataset, we can proceed to find the mean,
#median, and mode values of the features User Rating, Price, and Reviews
#Find the mean, median, mode values of the feature User Rating
user_rating_mean = data['User Rating'].mean()
user_rating_median = data['User Rating'].median()
user_rating_mode = st.mode(data['User Rating'])
print(f"User Rating - Mean: {user_rating_mean}, Median: {user_rating_median}, Mode: {user_rating_mode}")
#Find the mean, median, mode values of the feature Price
price_mean = data['Price'].mean()
price_median = data['Price'].median()
price_mode = st.mode(data['Price'])
print(f"Price - Mean: {price_mean}, Median: {price_median}, Mode: {price_mode}")
#Find the mean, median, mode values of the feature Reviews
reviews_mean = data['Reviews'].mean()
reviews_median = data['Reviews'].median()
reviews_mode = st.mode(data['Reviews'])
print(f"Reviews - Mean: {reviews_mean}, Median: {reviews_median}, Mode: {reviews_mode}")
#The code reads the dataset, checks for data types and null values, and then calculates the mean, median, and mode for the specified features.
