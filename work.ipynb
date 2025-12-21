

import pandas as pd

df1 = pd.read_csv("393JourneyDataExtract01Apr2024-14Apr2024.csv")
df2 = pd.read_csv("392JourneyDataExtract15Mar2024-31Mar2024.csv")
df3 = pd.read_csv("391JourneyDataExtract01Mar2024-14Mar2024.csv")
df4 = pd.read_csv("390JourneyDataExtract15Feb2024-29Feb2024.csv")
df5 = pd.read_csv("389JourneyDataExtract01Feb2024-14Feb2024.csv")
df6 = pd.read_csv("388JourneyDataExtract15Jan2024-31Jan2024.csv")
df7 = pd.read_csv("387JourneyDataExtract01Jan2024-14Jan2024.csv")
df8 = pd.read_csv("394JourneyDataExtract15Apr2024-30Apr2024.csv")
df9 = pd.read_csv("395JourneyDataExtract01May2024-14May2024.csv")
df10 = pd.read_csv("396JourneyDataExtract15May2024-31May2024.csv")
df11 = pd.read_csv("397JourneyDataExtract01Jun2024-14Jun2024.csv")
df12 = pd.read_csv("398JourneyDataExtract15Jun2024-30Jun2024.csv")
df13 = pd.read_csv("399JourneyDataExtract01Jul2024-14Jul2024.csv")
df14 = pd.read_csv("400JourneyDataExtract15Jul2024-31Jul2024.csv")
df15 = pd.read_csv("401JourneyDataExtract01Aug2024-14Aug2024.csv")
df16 = pd.read_csv("402JourneyDataExtract15Aug2024-26Aug2024.csv")
df17 = pd.read_csv("403JourneyDataExtract27Aug2024-17Sep2024.csv")
df18 = pd.read_csv("404JourneyDataExtract18Sep2024-30Sep2024.csv")
df19 = pd.read_csv("405JourneyDataExtract01Oct2024-14Oct2024.csv")
df20 = pd.read_csv("406JourneyDataExtract15Oct2024-31Oct2024.csv")
df21 = pd.read_csv("407JourneyDataExtract01Nov2024-14Nov2024.csv")
df22 = pd.read_csv("408JourneyDataExtract15Nov2024-30Nov2024.csv")
df23 = pd.read_csv("409JourneyDataExtract01Dec2024-14Dec2024.csv")
df24 = pd.read_csv("410JourneyDataExtract15Dec2024-31Dec2024.csv")


dfs = [df1, df2, df3, df4, df5, df6, df7, df8,
       df9, df10, df11, df12, df13, df14, df15, df16,
       df17, df18, df19, df20, df21, df22, df23, df24]

combined_df = pd.concat(dfs, ignore_index=True)

combined_df.head()

combined_df["Start date"] = pd.to_datetime(
    combined_df["Start date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

combined_df["End date"] = pd.to_datetime(
    combined_df["End date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)
combined_df.info()

combined_df['Total duration minutes'] = combined_df['Total duration (ms)'] / 60000

combined_df = combined_df.drop(columns=["Total duration (ms)"])
combined_df.info()

combined_df.isna().sum()
combined_df[combined_df.isna().any(axis=1)]
before = combined_df.shape[0]
combined_df.dropna(inplace=True)
after = combined_df.shape[0]
print("Rows removed due to missing values:", before - after)

combined_df.head()
combined_df.shape

combined_df.duplicated().sum()

combined_df['Total duration minutes'].describe().round(2)


max_row = combined_df.loc[
    combined_df['Total duration minutes'].idxmax()
]

max_row
print(max_row)

combined_df[
    combined_df['Total duration minutes'] > 20000
]

import matplotlib.pyplot as plt
plt.figure()
plt.hist(combined_df['Total duration minutes'], bins=50)
plt.yscale('log')
plt.xlabel('Total duration (minutes)')
plt.ylabel('Count (log scale)')
plt.title('Distribution of Total Duration (log scale)')
plt.show()

combined_df['Start station'].value_counts().head(1)


# Create Year-Month column
combined_df['YearMonth'] = combined_df['Start date'].dt.to_period('M')

# Count and get max per month
result = (
    combined_df
    .groupby(['YearMonth', 'Start station'])
    .size()
    .reset_index(name='count')
    .sort_values(['YearMonth', 'count'], ascending=[True, False])
    .groupby('YearMonth')
    .head(1)
)

result
print(result)

import pandas as pd



# Create Year-Month column
combined_df['YearMonth'] = combined_df['Start date'].dt.to_period('M')

# Group and find max per month
result = (
    combined_df
    .groupby(['YearMonth', 'End station'])
    .size()
    .reset_index(name='count')
    .sort_values(['YearMonth', 'count'], ascending=[True, False])
    .groupby('YearMonth')
    .head(1)
)

result
print(result)
clean_df = combined_df.copy()

import matplotlib.pyplot as plt


clean_df = combined_df.copy()
clean_df['YearMonth'] = clean_df['Start date'].dt.to_period('M')

monthly_counts = (
    clean_df.groupby('YearMonth')
    .size()
    .reset_index(name='Trip_Count')
    .sort_values('YearMonth')
)

plt.figure(figsize=(9,4))
plt.plot(monthly_counts['YearMonth'].astype(str), monthly_counts['Trip_Count'])
plt.xticks(rotation=45)
plt.xlabel("Year-Month")
plt.ylabel("Number of recorded trips")
plt.title("Number of Recorded Trips by Month (2024)")
plt.tight_layout()
plt.show()

clean_df['DayType'] = clean_df['Start date'].dt.dayofweek.apply(lambda x: 'Weekend' if x >= 5 else 'Weekday')

daytype_counts = clean_df['DayType'].value_counts().reset_index()
daytype_counts.columns = ['DayType', 'Trip_Count']
import matplotlib.pyplot as plt
plt.figure(figsize=(5,4))
plt.bar(daytype_counts['DayType'], daytype_counts['Trip_Count'])
plt.xlabel("Day type")
plt.ylabel("Number of recorded trips")
plt.title("Recorded Trips: Weekday vs Weekend (2024)")
plt.tight_layout()
plt.show()

clean_df['WeekdayNum'] = clean_df['Start date'].dt.dayofweek


clean_df['DayType'] = clean_df['WeekdayNum'].apply(
    lambda x: 'Weekend' if x >= 5 else 'Weekday'
)

weekday_weekend_counts = (
    clean_df
    .groupby('DayType')
    .size()
    .reset_index(name='Trip_Count')
)

print(weekday_weekend_counts)

top_start = clean_df['Start station'].value_counts().head(10).reset_index()
top_start.columns = ['Start station', 'Trip_Count']
import matplotlib.pyplot as plt
plt.figure(figsize=(9,4))
plt.barh(top_start['Start station'], top_start['Trip_Count'])
plt.gca().invert_yaxis()
plt.xlabel("Number of recorded trips")
plt.ylabel("Start station")
plt.title("Top 10 Start Stations by Recorded Trips (2024)")
plt.tight_layout()
plt.show()


station_trip_counts = (
    clean_df
    .groupby('Start station')
    .size()
    .reset_index(name='Trip_Count')
)

top_10_stations = (
    station_trip_counts
    .sort_values('Trip_Count', ascending=False)
    .head(10)
)

print(top_10_stations)
