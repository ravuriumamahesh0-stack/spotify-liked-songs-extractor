
import os
import csv
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

# 1. Authenticate and create Spotify connection
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope="user-library-read"))

print("Fetching your liked songs... this might take a moment!")

# 2. Open a new CSV file to save our data
with open('my_liked_songs.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    
    # Write the header row for our spreadsheet
    writer.writerow(['Song Name', 'Artist', 'Album'])

    # 3. Fetch the first batch of songs (max limit is 50 per request)
    results = sp.current_user_saved_tracks(limit=50)

    # 4. Loop through pages until we get every single song
    while results:
        for item in results['items']:
            track = item['track']
            song_name = track['name']
            artist_name = track['artists'][0]['name']
            album_name = track['album']['name']
            #print(f"{index + 1}. {song_name} by {artist_name}")

            # Save this song's details to the CSV file
            writer.writerow([song_name, artist_name, album_name])
            
        # Check if there is another page of songs to fetch
        if results['next']:
            results = sp.next(results)
        else:
            results = None # We reached the end!

print("Success! Check your folder for the 'my_liked_songs.csv' file.")