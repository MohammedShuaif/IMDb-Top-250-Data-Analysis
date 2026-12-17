
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("IMDb_Cleaned.csv")

# Convert Movie Duration into Minutes

def convert_duration(duration):
    hours = 0
    minutes = 0

    parts = duration.split()

    for part in parts:
        if "h" in part:
            hours = int(part.replace("h", ""))

        elif "m" in part:
            minutes = int(part.replace("m", ""))

    return hours * 60 + minutes


df["Duration_Minutes"] = df["Duration"].apply(convert_duration)

# Average Movie Duration
average_duration = df["Duration_Minutes"].mean()

print("\nAverage Movie Duration:", round(average_duration, 2), "minutes")

# Shortest Movie
shortest = df.loc[df["Duration_Minutes"].idxmin()]

print("\nShortest Movie:", shortest["Movie_Title"])
print("Duration:", shortest["Duration_Minutes"], "minutes")

# Longest Movie
longest = df.loc[df["Duration_Minutes"].idxmax()]

print("\nLongest Movie:", longest["Movie_Title"])
print("Duration:", longest["Duration_Minutes"], "minutes")

# Top 10 Longest Movies
longest_10 = df.nlargest(10, "Duration_Minutes")

print("\nTop 10 Longest Movies:")
print(longest_10[["Movie_Title", "Duration_Minutes"]])


print("\nDuration in Minutes:")
print(df[["Movie_Title", "Duration_Minutes"]].head(10))

# Check Movie Duration Values
print("\nDuration Values:")
print(df["Duration"].head(10).to_list())
# Convert Vote Count into Numbers
votes = df["Vote_Count"].str.replace("\xa0", "", regex=False)
votes = votes.str.strip().str.strip("()")
votes = votes.str.replace(",", "", regex=False)
votes = votes.str.replace("M", "e6", regex=False)
votes = votes.str.replace("K", "e3", regex=False)

df["Vote_Count"] = votes.astype(float)

# Top 10 Most-Voted Movies
most_voted = df.nlargest(10, "Vote_Count")

print("\nTop 10 Most-Voted Movies:")
print(most_voted[["Movie_Title", "Vote_Count"]])

# Check Vote Count Values
print("Vote Count Values:")


# Top 10 Highest-Rated Movies
top_10 = df.nlargest(10, "IMDb_Rating")

print("\nTop 10 Highest-Rated Movies:")
print(top_10[["Movie_Title", "IMDb_Rating"]])

# Average IMDb Rating
average_rating = df["IMDb_Rating"].mean()
print("\nAverage IMDb Rating:", average_rating)

# Highest Rated Movie
highest = df.loc[df["IMDb_Rating"].idxmax()]
print("\nHighest Rated Movie:", highest["Movie_Title"])
print("Rating:", highest["IMDb_Rating"])

# Oldest and Newest Movies
oldest = df.loc[df["Release_Year"].idxmin()]
newest = df.loc[df["Release_Year"].idxmax()]

print("\nOldest Movie:", oldest["Movie_Title"])
print("Release Year:", oldest["Release_Year"])

print("\nNewest Movie:", newest["Movie_Title"])
print("Release Year:", newest["Release_Year"])

# Movies by Release Year
year_counts = df["Release_Year"].value_counts().sort_index()
print("\nMovies by Release Year:")
print(year_counts)

# Rating Distribution
rating_8_to_8_4 = ((df["IMDb_Rating"] >= 8.0) & (df["IMDb_Rating"] < 8.5)).sum()

rating_8_5_to_8_9 = ((df["IMDb_Rating"] >= 8.5) & (df["IMDb_Rating"] < 9.0)).sum()

rating_9_plus = (df["IMDb_Rating"] >= 9.0).sum()

print("\nMovies rated 8.0 - 8.4:", rating_8_to_8_4)
print("Movies rated 8.5 - 8.9:", rating_8_5_to_8_9)
print("Movies rated 9.0 and above:", rating_9_plus)

# Movies by Decade
df["Decade"] = (df["Release_Year"] // 10) * 10
decade_counts = df["Decade"].value_counts().sort_index()

plt.figure(figsize=(12, 6))
decade_counts.plot(kind="bar")

plt.title("IMDb Top 250 Movies by Decade")
plt.xlabel("Release Decade")
plt.ylabel("Number of Movies")
plt.show()

# Rating Distribution Graph
rating_labels = ["8.0 - 8.4", "8.5 - 8.9", "9.0 and above"]

rating_counts = [
    rating_8_to_8_4,
    rating_8_5_to_8_9,
    rating_9_plus
]

plt.figure(figsize=(8, 5))
plt.bar(rating_labels, rating_counts)

plt.title("IMDb Movie Rating Distribution")
plt.xlabel("Rating Range")
plt.ylabel("Number of Movies")
plt.show()

# Top 10 Most-Voted Movies - Bar Chart

top_10_votes = df.nlargest(10, "Vote_Count")

plt.figure(figsize=(12, 6))

plt.barh(
    top_10_votes["Movie_Title"],
    top_10_votes["Vote_Count"]
)

plt.xlabel("Number of Votes")
plt.ylabel("Movie Title")
plt.title("Top 10 Most-Voted IMDb Movies")

plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig("Top_10_Most_Voted.png")
plt.show()

# Top 10 Highest-Rated Movies - Bar Chart

top_10_rated = df.nlargest(10, "IMDb_Rating")

top_10_rated = top_10_rated.sort_values(
    "IMDb_Rating",
    ascending=True
)

plt.figure(figsize=(12, 6))

plt.barh(
    top_10_rated["Movie_Title"],
    top_10_rated["IMDb_Rating"]
)

plt.xlabel("IMDb Rating")
plt.ylabel("Movie Title")
plt.title("Top 10 Highest-Rated IMDb Movies")

plt.tight_layout()

plt.savefig("Top_10_Highest_Rated.png")
plt.show()

# Top 10 Longest Movies - Bar Chart

top_10_longest = df.nlargest(10, "Duration_Minutes")

top_10_longest = top_10_longest.sort_values(
    "Duration_Minutes",
    ascending=True
)

plt.figure(figsize=(12, 6))

plt.barh(
    top_10_longest["Movie_Title"],
    top_10_longest["Duration_Minutes"]
)

plt.xlabel("Duration (Minutes)")
plt.ylabel("Movie Title")
plt.title("Top 10 Longest IMDb Movies")

plt.tight_layout()

plt.savefig("Top_10_Longest_Movies.png")
plt.show()


