#!/usr/bin/env python
# coding: utf-8

# ## Mission 2 - Exploring and Analyzing Data with Pandas
# 
# New notebook

# ## Mission 2 - Exploring and Analyzing Data with Pandas
# 
# Objective:
# 
# In this mission, you will perform Exploratory Data Analysis (EDA) and basic data manipulation using Pandas. You will work with a dataset that includes information about employees and apply various data transformation techniques, including handling missing values, filtering, and performing basic data analysis.
# 
# Dataset Overview:
# 
# The dataset contains the following columns:
# 
# employee_id: Unique identifier for each employee.
# 
# name: Name of the employee.
# 
# age: Age of the employee.
# 
# department: The department where the employee works (e.g., HR, Engineering, Marketing).
# 
# salary: Annual salary of the employee.
# 
# work_experience: Number of years of work experience the employee has.
# 
# 

# ## Task 1: Load the Data
# Objective: Load the dataset into a Pandas DataFrame.
# 
# Instructions:
# 
# Create a DataFrame from the provided dataset.
# 
# Display the first few rows of the dataset to ensure it loaded correctly.

# In[29]:


import pandas as pd

# Create a basic dataset
datad = {
    'employee_id': range(1, 21),
    'name': ['John', 'Jane', 'Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Hannah', 'Ivy', 'Jack', 'Karen', 'Leo', 'Mia', 'Nina', 'Olivia', 'Paul', 'Quinn', 'Rita'],
    'age': [22, 25, 28, 35, 40, 42, 50, 60, 65, 30, 28, 24, 37, 41, 48, 33, 29, 32, 45, 38],
    'department': ['HR', 'Engineering', 'Marketing', 'Finance', 'Sales', 'HR', 'Engineering', 'Marketing', 'Finance', 'Sales', 'HR', 'Engineering', 'Marketing', 'Finance', 'Sales', 'HR', 'Engineering', 'Marketing', 'Finance', 'Sales'],
    'salary': [50000, 60000, 55000, 75000, 80000, 85000, 100000, 110000, 120000, 65000, 67000, 72000, 85000, 90000, 95000, 48000, 67000, 70000, 80000, 88000],
    'work_experience': [1, 3, 5, 7, 10, 12, 15, 18, 20, 3, 1, 6, 4, 8, 5, 7, 3, 2, 6, 5],
}

df=pd.DataFrame(datad)


# ### Task 2: Data Exploration
# 
# Objective: Explore the dataset to get an understanding of its structure.
# 
# Instructions:
# 
# Check for missing values in the dataset.
# 
# Get the summary statistics of numeric columns (age, salary, work_experience).

# In[ ]:





# In[30]:


missing_values = df.isnull()
display(missing_values)
##nothing missing


# In[31]:


meanage = df['age'].mean()
medianage = df['age'].median()
modeage = df['age'].mode()[0]
stdage = df['age'].std()

meansal = df['salary'].mean()
mediansal = df['salary'].median()
modesal = df['salary'].mode()[0]
stdsal = df['salary'].std()

meanwe = df['work_experience'].mean()
medianwe = df['work_experience'].median()
modewe = df['work_experience'].mode()[0]
stdwe = df['work_experience'].std()


# In[32]:


print("mean age", meanage)
print("mean salary" ,meansal) 
print("mean work ex ",meanwe)
print("median age ",medianage)
print("median salary ",mediansal)
print("median work ex ",medianwe)
print("mode age ",modeage)
print("mode salary ",modesal)
print("mode work ex ",modewe)
print("standard dev age ",stdage)
print("standard dev salary ",stdsal)
print("standard dev work ex ",stdwe)


# In[33]:


datas =pd.DataFrame ({
    'employee_id': range(1, 21),
    'name': ['John', 'Jane', 'Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Hannah', 'Ivy', 'Jack', 'Karen', 'Leo', 'Mia', 'Nina', 'Olivia', 'Paul', 'Quinn', 'Rita'],
    'age': [22, 25, 28, 35, 40, 42, 50, 60, 65, 30, 28, 24, 37, 41, 48, 33, 29, 32, 45, 38],
    'department': ['HR', 'Engineering', 'Marketing', 'Finance', 'Sales', 'HR', 'Engineering', 'Marketing', 'Finance', 'Sales', 'HR', 'Engineering', 'Marketing', 'Finance', 'Sales', 'HR', 'Engineering', 'Marketing', 'Finance', 'Sales'],
    'employee_salary': [50000, 60000, 55000, 75000, 80000, 85000, 0, 0, 0, 65000, 67000, 72000, 85000, 0, 0, 48000, 67000, 70000, 80000, 0],
    'work_experience': [1, 3, 5, 7, 10, 12, 15, 18, 20, 3, 1, 6, 4, 8, 5, 7, 3, 2, 6, 5],
})

dfs=pd.DataFrame(datas)


# ### Task 3: Data Transformation
# 
# Objective: Perform basic data transformations such as creating new columns and renaming existing ones.
# 
# Instructions:
# 
# Create a new column called years_to_retirement by subtracting the age from 65.
# 
# Rename the salary column to annual_salary.
# 
# Sort the DataFrame based on work_experience in descending order.

# In[34]:


df.rename(columns={'salary':'annual_salary'},inplace=True)


# In[35]:


df['years_to_retirement'] = df['age'].apply(lambda x: 65-x)
display(df)


# ### Task 4: Handling Missing Data
# 
# Objective: Handle missing data (if any).
# 
# Instructions:
# 
# Introduce some missing values in the annual_salary column.
# 
# Handle the missing data by either filling it with the mean salary or dropping the rows with missing values.

# In[36]:


df.set_index('employee_id', inplace=True)


# In[37]:


import numpy as np


# In[38]:


dfs['annual_salary'] = dfs['employee_salary'].apply(lambda x: np.nan if x == 0 else x)
display(dfs)


# In[39]:


dfs['employee_salary'] = (
    dfs['employee_salary']
    .replace(0, pd.NA)
    .fillna(dfs['employee_salary'].mean())
)
display(dfs)


# ## Task 5: Data Filtering and Selection
# Objective: Select specific data based on conditions.
# 
# Instructions:
# 
# Filter the data to show only employees who are older than 30.
# 
# Select only the columns name, age, and annual_salary.

# In[56]:


df_filter1 = df[df['age'] > 30]
df_filter2 = df_filter1[['name', 'age','annual_salary']]


# In[58]:


display (df_filter1)
## this is filtered for above 30 years old


# In[57]:


display(df_filter2)
## this is filtered oler than 30 and the selected columns


# ### Task 6: Data Aggregation
# Objective: Perform group-based aggregation.
# 
# Instructions:
# 
# Group the data by department and calculate the average salary for each department.

# In[67]:


df_aggregate = df.groupby('department')['annual_salary'].mean('annual_salary').reset_index().sort_values(by='annual_salary', ascending=False)
## aggregated by grouping the departments with the mean of annual_salary and sorted decending. of note the guys who handle the finances get the bigger cut :)


# In[66]:


display(df_aggregate)


# Good work

# In[ ]:




