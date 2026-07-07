
import os
import csv
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from spotipy.exceptions import SpotifyException # We need to import the error type

load_dotenv()

# 1. Authenticate and create our Spotify connection
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope="user-library-read"))

print("Fetching your liked songs... this might take a moment!")

# 2. Open a new CSV file to save our data
with open('my_liked_songs.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    
    # Write the header row for our spreadsheet
    writer.writerow(['Song Name', 'Artist', 'Album'])

    try:
        # 3. Try to fetch the first batch of songs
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

    except SpotifyException as e:
        # 5. Catch the specific 403 Premium Error and print a clean message
        if e.http_status == 403:
            print("\n❌ SCRIPT HALTED: Premium Account Required")
            print("Spotify's Developer Policy now requires the app owner to have an active Spotify Premium subscription to fetch user data.")
            print("Please upgrade your account or use an account with Premium to run this script.")
        else:
            # Catch any other Spotify errors just in case
            print(f"\n❌ An unexpected Spotify error occurred: {e.msg}")
    
    except Exception as e:
        # Catch any non-Spotify errors (like internet disconnecting)
        print(f"\n❌ A general error occurred: {e}")