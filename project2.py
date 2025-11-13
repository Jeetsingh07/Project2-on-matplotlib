import pandas as pd
import matplotlib.pyplot as plt
# ✅ Load Excel file
df= pd.read_excel(r"C:\Users\jeetk\OneDrive\Desktop\Pandas\matplotlib\file_example_XLS_1000.xls", sheet_name='Sheet1',)
# ✅ Drop missing values
df = df.dropna(subset=['First Name', 'Last Name', 'Gender', 'Country', 'Age', 'Date', 'Id'])
# ✅ Count values for different columns
country_count = df['Country'].value_counts().head(100)
# gender_count = df['gender'].value_counts()
age_count = df['Age'].value_counts().head(100)      
# fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes[0, 0].bar(country_count.index, country_count.values, color='skyblue', edgecolor='black')
axes[0, 0].set_title('Top 10 Countries by Number of Entries')
axes[0, 0].set_xlabel('Country')
axes[0, 0].set_ylabel('Number of Entries')
# axes[0, 0].tick_params(axis='x', rotation=45)
# --- Plot
# 2: Entries
# # by Gender ---
# axes[0, 1].bar(gender_count.index,  gender_count.values, color='lightgreen', edgecolor='black')
# axes[0, 1].set_title('Number of Entries by Gender')
# axes[0, 1].set_xlabel('Gender')
# axes[0, 1].set_ylabel('Number of Entries')          
# --- Plot 3: Entries by Age ---
axes[1, 0].bar(age_count.index, age_count.values, color='salmon', edgecolor='black')
axes[1, 0].set_title('Top 10 Ages by Number of Entries')    
axes[1, 0].set_xlabel('Age')
axes[1, 0].set_ylabel('Number of Entries')
# # --- Plot 4: Entries by Score ---
# axes[1, 1].bar(score_count.index, score_count.values, color='plum', edgecolor='black')
# axes[1, 1].set_title('Top 10 Scores by Number of Entries')  
# axes[1, 1].set_xlabel('Score')
# axes[1, 1].set_ylabel('Number of Entries')
# # ✅ Adjust layout
plt.tight_layout()
plt.show()
