"""
Music Data Analysis Pipeline

This project reads a CSV file of music data, analyzes it using Python functions,
and generates summaries, statistics, and insights. It also exports a report of
top-rated songs.

Author: Chloe Williamson
"""
DATASET = "music.csv"

import csv

def load_data(filepath):
    """
Reads a CSV file and converts it into a list of dictionaries.

    Parameters:
        filepath (str): The path to the CSV file.

    Returns:
        list: A list of dictionaries where each dictionary represents a row.
    """

    list = []
    with open(filepath, "r") as file: # Opens file and reads it
        reader = csv.reader(file) # Allows you to read the file line by line

        column_names = next(reader) # reads the first row to get column names

        for row in reader: # go through each music row 

            song = {} # makes and empty dictionary for each row

            # converts each row into a dictionary with column names as keys
            for i in range(len(column_names)):
                song[column_names[i]] = row[i] # match column name to value
            
            list.append(song)
    return list 

# Putting the data from the file into dictionaries and put in into the list
# makes dictionaries from the data in the csv to them put into the list

# finds the number of matched criteria
def filter_data(data, column, value):
    """
   Filters the dataset and returns rows that match a given value in a column.

    Parameters:
        data (list): The dataset (list of dictionaries).
        column (str): The column to filter by.
        value (str): The value to match.

    Returns:
        list: A list of dictionaries that match the condition.
    """
    filter_list = [] # creating an empty list that will contain songs that match with description

    for row in data: # going through each row in list
        if row [column] == value: # for each song, I check is a specific column - like genre matches the value im looking for
            filter_list.append(row)

    return filter_list

def get_category_stats(data, column):
    """
    Calculates the minimum, maximum, and average for a numeric column.

    Parameters:
        data (list): The dataset (list of dictionaries).
        column (str): The column containing numeric values.

    Returns:
        tuple: A tuple containing (min, max, average).
    """
    numbers = []
    for row in data:
        numbers.append(float(row[column])) # turns columns values into decimal numbers
         

    low = min(numbers)
    high = max(numbers)
    avg = round(sum(numbers) / len(numbers), 2)

    return low, high, avg
    
def summarize(data):
    """
    Generates a summary of the dataset including total records, unique genres, and average rating.

    Parameters:
        data (list): The dataset (list of dictionaries).

    Returns:
        dict: A dictionary with total records, unique genres, and average rating. 
    """
    total_records = len(data) # total amount of songs
    genres = []

    for row in data: # goes through every song and if the genre of song was not in list then it added it
        if row["genre"] not in genres:
            genres.append(row["genre"])

    unique_genre = len(genres)
    low, high, avg = get_category_stats(data, "rating")
    average_rating = avg # we only need the average part here

    return {
        "total_records": total_records,
        "unique_genres": unique_genre,
        "average_rating": average_rating
    }

def display_summary(data):
    """
    Displays a formatted summary of the dataset.

    Parameters:
        data (list): The dataset (list of dictionaries).

    Returns:
        None
    """
    summary = summarize(data) # calls summarize
    # prints summary
    print("------- MUSIC DATA SUMMARY ------")
    print("Total Records", summary["total_records"])
    print("Number of Genres:", summary["unique_genres"])
    print("Average Rating:", summary["average_rating"])

def generate_insights(data):
    """
     Analyzes the dataset and returns key insights such as highest and lowest rated songs.

    Parameters:
        data (list): The dataset (list of dictionaries).

    Returns:
        list: A list of strings containing insights.
    """
    insights = [] # list will store all insight sentences
    
    highest_rated = data[0] #starts by assuming the first song is the highest 
    for row in data:
        if float(row["rating"]) > float(highest_rated["rating"]): 
            highest_rated = row # save this song as the new highest
    insights.append("The highest rated song is " + highest_rated["title"] + "with a rating of " + highest_rated["rating"])

    lowest_rated = data[0] #start by assuming 
    for row in data: # check every song
        if float(row["rating"]) < float(lowest_rated["rating"]): # if this song rating is smaller
            lowest_rated = row # save this song as the new lowest
    insights.append("The lowest rated song is " + lowest_rated["title"] + "with a rating of " + lowest_rated["rating"])

    highest_value_song = data[0] # Starts with the first song
    for row in data: # Check every song
        if float(row["value"]) > float(highest_value_song["value"]): # compare values
            highest_value_song = row #save the new highest value song
    insights.append("The highest value song is " + highest_value_song["title"] + " with a value of " + highest_value_song["value"])

# going to put the strings into a list

    return insights

def export_report(data, output_filepath, top_n=5):
    """
    Creates a text report with summary statistics and top-rated songs.

    Parameters:
        data (list): The dataset (list of dictionaries).
        output_filepath (str): The file path to save the report.
        top_n (int): Number of top songs to include.

    Returns:
        None
    """
    summary = summarize(data) # First, it gets overall stats (songs, genres, avg )

    sorted_data = data[:] # makes copy of data 
# sorts songs from highest ratings to lowest rating using a loop
    for i in range(len(sorted_data)):
        for j in range(i + 1, len(sorted_data)):
            if float(sorted_data[j]["rating"]) > float(sorted_data[i]["rating"]):
                temp = sorted_data[i]
                sorted_data[i] = sorted_data[j]
                sorted_data[j] = temp
                # if one song has a higher rating than another, it swaps them

    # opens a file to write the report
    with open(output_filepath, "w") as file:
        file.write("MUSIC REPORT\n")
        file.write("-------------------------\n\n")

        file.write("OVERVIEW\n")
        file.write("-------\n")
        file.write(f"Total records: {summary['total_records']}\n")
        file.write(f"Number of Genres: {summary['unique_genres']}\n")
        file.write(f"Average Rating: {summary['average_rating']}\n\n")

        file.write("TOP " + str(top_n) + " SONGS BY RATING\n")
        file.write("-------------------------\n")

        # writes only the top_n (5) songs

        for i in range(top_n):
            song = sorted_data[i]
            file.write(
                song["title"] + " | Year: " + song["year"] +
                " | Genre: " + song["genre"] +
                " | Rating: " + song["rating"] +
                " | Value: " + song["value"] + "\n"
            )

    

if __name__ == "__main__":

    music = load_data(DATASET) 
    pop_music = filter_data(music, "genre", "pop")
    print(pop_music)

    print(get_category_stats(music, "rating"))

    display_summary(music)

    insights = generate_insights(music)

    for insight in insights:
        print(insight)
    
    export_report(music, "music_report.txt")
    print("Report created.")
