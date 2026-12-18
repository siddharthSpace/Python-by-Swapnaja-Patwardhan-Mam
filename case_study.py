import numpy as np 
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the tips dataset
tips = sns.load_dataset('tips')

total_bill_np = tips['total_bill'].to_numpy()
print(total_bill_np)

missing_total_bill = tips['total_bill'].isna().sum()
missing_tip = tips['tip'].isna().sum()
print("Missing total_bill:", missing_total_bill)
print("Missing tip:", missing_tip)

median_tip = tips['tip'].median()
tips['tip'] = tips['tip'].fillna(median_tip)
print("Median tip:", median_tip)



#3  Fill missing tip with the median (5m)

median_tip = tips['tip'].median()
tips['tip'] = tips['tip'].fillna(median_tip)

print("\nMedian tip:", median_tip)
print("Missing tip values after filling:", tips['tip'].isnull().sum())


#4 Rank customers by tip percentage (5m)

tips['tip_percent'] = (tips['tip'] / tips['total_bill'] * 100)
tips['tip_rank'] = tips['tip_percent'].rank(ascending = False)

print("\nTop 5 ranked customers by tip percentage :")
print(tips[['total_bill', 'tip' , 'tip_percent' , 'tip_rank']].head())



