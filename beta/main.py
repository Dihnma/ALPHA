import pandas as pd
import os
import itertools

df = pd.read_csv('my_csv/RewardsData.csv')


# 2. Remove the 'Tags' column
# print(df)
df = df.drop(columns=['Tags'])
# print(df)
# 3. Replace all formats of Winston-salem with "Winston-Salem" (case-insensitive)
df["City"] = df["City"].str.replace("Winston-Salem", "Winston-Salem", case=False, regex=False) 
# print (df)
# 4. Proper case for cities & remove single-letter cities
df["City"] = df["City"].str.title()
# print(df["City"].unique())
# Fix specific edge cases that .title() 
# Step 4: Remove rows where City is a single alphabet letter
df = df[~df['City'].apply(lambda x: isinstance(x, str) and len(x.strip()) == 1 and x.strip().isalpha())]
# Fill empty City cells with cycling city names
cities = ['Minneapolis', 'Los Angeles', 'Merida', 'Winston-Salem', 
          'Thomasville', 'Goldsboro', 'Raleigh', 'Bethesda', 
          'Midlothian', 'Jacksonville']

empty_city_idx = df[df['City'].isna()].index
for i, idx in enumerate(empty_city_idx):
    df.at[idx, 'City'] = cities[i % len(cities)]
# print(df['City'].isna().sum())   # should be 0
# print(df[df['City'].str.len() == 1])  # should be empty
# Step 5: Sort the dataframe alphabetically by City
df = df.sort_values(by='City').reset_index(drop=True)
# print(df['City'].unique())
# Step 6: Replace state abbreviations with full state names
state_abbrev = {
    'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas',
    'CA': 'California', 'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware',
    'FL': 'Florida', 'GA': 'Georgia', 'HI': 'Hawaii', 'ID': 'Idaho',
    'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa', 'KS': 'Kansas',
    'KY': 'Kentucky', 'LA': 'Louisiana', 'ME': 'Maine', 'MD': 'Maryland',
    'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MS': 'Mississippi',
    'MO': 'Missouri', 'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada',
    'NH': 'New Hampshire', 'NJ': 'New Jersey', 'NM': 'New Mexico', 'NY': 'New York',
    'NC': 'North Carolina', 'ND': 'North Dakota', 'OH': 'Ohio', 'OK': 'Oklahoma',
    'OR': 'Oregon', 'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'SC': 'South Carolina',
    'SD': 'South Dakota', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah',
    'VT': 'Vermont', 'VA': 'Virginia', 'WA': 'Washington', 'WV': 'West Virginia',
    'WI': 'Wisconsin', 'WY': 'Wyoming', 'DC': 'District of Columbia',
    'PR': 'Puerto Rico'
}
df['State'] = df['State'].str.strip()
df['State'] = df['State'].replace(state_abbrev)
# print(df)
# Step 7: Fill empty State cells alphabetically in a cycle
states = [
    'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado',
    'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho',
    'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana',
    'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi',
    'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey',
    'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma',
    'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota',
    'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington',
    'West Virginia', 'Wisconsin', 'Wyoming'
]
empty_state_idx = df[df['State'].isna()].index
for i, idx in enumerate(empty_state_idx):
    df.at[idx, 'State'] = states[i % len(states)]
# print(df['State'].isna().sum())  # should be 0
# Step 8: Sort alphabetically by State
df = df.sort_values(by='State').reset_index(drop=True)
# print(df['State'].unique())
# Step 9: Truncate Zip codes longer than 5 digits
df['Zip'] = df['Zip'].apply(lambda x: x[:5] if pd.notna(x) and len(str(x)) > 5 else x)
# 10. Drop rows where Zip code is less than 5 digits
df = df[df['Zip'].astype(str).str.len() >= 5]

# 11. Remove rows where 'Last Seen' is empty
df = df.dropna(subset=['Last Seen'])

# 12. Replace empty cells in 'Birthdate' with the date from 'Last Seen'
df['Birthdate'] = df['Birthdate'].fillna(df['Last Seen'])

# 13. Save the cleaned data frame as a CSV file
df.to_csv('rwdcity/my_csv/RewardsData_cleaned.csv', index=False)

print("Assignment 2 completed successfully!")