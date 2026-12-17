import pandas as pd

# Read the IMDb CSV file
df = pd.read_csv("imdb.com_chart_top_.csv")

# Rename the columns
df = df.rename(columns={
    "Title": "Movie_Title",
    "Title_URL": "Movie_URL",
    "Image": "Poster_URL",
    "ipclockupoverlay_URL": "Overlay_URL",
    "ipcsignpost_text": "Rank",
    "ipcinlinelist_item": "Release_Year",
    "ipcinlinelist_item1": "Duration",
    "ipcinlinelist_item2": "Certificate",
    "ipcratingstarrating": "IMDb_Rating",
    "ipcratingstarvotecount": "Vote_Count",
    "ipcratingstarrate": "Rating_Action",
    "ipcbtn_text": "Watchlist_Action"
})

# Save the cleaned dataset
df.to_csv("IMDb_Cleaned.csv", index=False, encoding="utf-8-sig")

print("Column names updated successfully!")
print(df.head())