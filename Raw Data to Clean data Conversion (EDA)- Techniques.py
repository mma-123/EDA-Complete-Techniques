#!/usr/bin/env python
# coding: utf-8

# # Loading Dataset

# In[1]:


import pandas as pd


# In[2]:


pd.__version__


# In[3]:


emp = pd.read_excel(r"C:/Users/smak_/Desktop/NareshITechnologies/EDA-Aug25th/my-work/EDA-mywork-Aug28th/Rawdata.xlsx")


# In[4]:


emp


# In[5]:


id(emp)


# In[6]:


emp.columns


# In[7]:


emp.shape


# In[8]:


emp.head()


# In[9]:


emp.tail()


# In[10]:


emp.info()


# In[11]:


emp


# In[12]:


emp.isnull()


# In[13]:


emp.isna()


# In[14]:


emp.isnull().sum()


# # DATA CLEANING OR DATA CLEANISING

# In[15]:


emp


# In[16]:


emp["Name"]


# In[17]:


emp['Name'] = emp['Name'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[18]:


emp['Name']


# In[19]:


emp


# In[20]:


emp['Domain']


# In[21]:


emp['Domain'] = emp['Domain'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[22]:


emp['Domain']


# In[23]:


emp


# In[24]:


emp['Age']


# In[25]:


emp['Age'] = emp['Age'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[26]:


emp['Age']


# In[27]:


emp['Age'] = emp['Age'].str.extract('(\\d+)') # r(r'(\\d+))


# In[28]:


emp['Age']


# In[29]:


emp


# In[30]:


emp['Location']


# In[31]:


emp['Location'] = emp['Location'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[32]:


emp['Location']


# In[33]:


emp


# In[34]:


emp['Salary']


# In[35]:


emp['Salary'] = emp['Salary'].str.replace(r'\W', '', regex = True) # NON Word characters


# In[36]:


emp['Salary']


# In[37]:


emp


# In[38]:


emp['Exp']


# In[39]:


emp['Exp'] = emp['Exp'].str.extract('(\\d+)') # r(r'(\\d+))


# In[40]:


emp['Exp']


# In[41]:


emp


# In[42]:


clean_data = emp.copy()


# In[43]:


clean_data


# # Applying EDA Technique

# Missing values treatment for numerical data

# In[44]:


clean_data


# In[45]:


clean_data.isnull().sum()


# In[46]:


clean_data['Age']


# In[47]:


import numpy as np


# In[48]:


clean_data['Age'] = clean_data['Age'].fillna(np.mean(pd.to_numeric(clean_data['Age'])))


# In[49]:


clean_data['Age']


# In[50]:


clean_data


# In[51]:


clean_data['Exp']


# In[52]:


clean_data['Exp'] = clean_data['Exp'].fillna(np.mean(pd.to_numeric(clean_data['Exp'])))


# In[53]:


clean_data['Exp']


# In[54]:


clean_data


# Missing value treatment for categorical data

# In[55]:


clean_data['Location'].isnull().sum()


# In[56]:


clean_data['Location']


# In[57]:


clean_data['Location'] = clean_data['Location'].fillna(clean_data['Location'].mode()[0])


# In[58]:


clean_data ['Location']


# In[59]:


clean_data


# In[60]:


emp.info()


# In[61]:


clean_data.info()


# In[62]:


clean_data['Age'] = clean_data['Age'].astype(int)


# In[63]:


clean_data.info()


# In[64]:


clean_data['Salary'] = clean_data['Salary'].astype(int)


# In[65]:


clean_data.info()


# In[66]:


clean_data['Exp'] = clean_data['Exp'].astype(int)


# In[67]:


clean_data.info()


# How to convert to Category

# In[68]:


clean_data['Name'] = clean_data['Name'].astype('category')
clean_data['Domain'] = clean_data['Domain'].astype('category')
clean_data['Location'] = clean_data['Location'].astype('category')


# In[69]:


clean_data.info()


# In[70]:


clean_data.to_csv('clean_data.csv')


# In[71]:


import os
os.getcwd()


# In[72]:


clean_data


# In[74]:


import matplotlib.pyplot as plt # visualization
import seaborn as sns


# In[75]:


import warnings
warnings.filterwarnings('ignore')


# In[76]:


clean_data['Salary']


# In[77]:


vis1 = sns.distplot(clean_data['Salary'])
#plt.show(vis1)


# In[78]:


vis2 = plt.hist(clean_data['Salary'])


# In[79]:


vis4 = sns.lmplot(data=clean_data, x = 'Exp', y = 'Salary')


# In[81]:


vis5 = sns.lmplot(data= clean_data, x = 'Exp',y = 'Salary', fit_reg = False )


# In[82]:


clean_data.columns


# In[83]:


clean_data


# In[84]:


X_iv = clean_data[['Name', 'Domain', 'Age', 'Location', 'Exp']]


# In[85]:


X_iv


# In[86]:


y_dv = clean_data[['Salary']]


# In[87]:


y_dv


# In[88]:


clean_data


# In[89]:


imputation = pd.get_dummies(clean_data, dtype = int)


# In[90]:


imputation


# In[91]:


clean_data


# In[92]:


len(clean_data)


# In[93]:


imputation.columns


# In[95]:


len(imputation.columns)


# In[ ]:




