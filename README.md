# Spotify Liked Songs Extractor 🎵

## 💡 Why I Built This
I created this project to solve a genuine personal pain point. After using a specific music app for a long time, the sudden increase in ads and premium paywalls made me want to switch to a new platform. However, the thought of manually searching and re-adding my library of over 1,000+ liked songs to a new app was incredibly frustrating and time-consuming. 

Instead of doing it by hand, I built this script to automate the extraction process. It frees my music library from being locked into one app, turning my saved tracks into a portable CSV file so I can easily migrate my music anywhere.

A Python script that securely authenticates with the Spotify Web API using OAuth 2.0 to extract a user's entire library of "Liked Songs" and exports them into a clean, formatted CSV spreadsheet.

## 🚀 Features
* **Secure Authentication:** Utilizes `spotipy` and OAuth 2.0 flow to handle user login.
* **Environment Variables:** Keeps sensitive Client IDs and Secrets secure using `python-dotenv`.
* **Data Pagination:** Automatically loops through API limits to fetch the entire music library, not just the first page.
* **CSV Export:** Formats and writes the extracted JSON data (Song Name, Artist, Album) into a standard `.csv` file.

## 🛠️ Technologies Used
* Python 3
* Spotipy (Spotify Web API Library)
* OAuth 2.0
* python-dotenv

## ⚠️ Important Note on API Access
*As of recent Spotify Developer Policy updates, the Web API now strictly requires the app owner to have an active **Spotify Premium** subscription to successfully fetch user data (preventing `403 Forbidden` errors). This script is fully functional and architecturally complete, but requires a Premium account to execute the final data pull.*

## 📊 Sample Output
When the script runs successfully, it generates a `my_liked_songs.csv` file structured like this:

| Song Name | Artist | Album |
| :--- | :--- | :--- |
| Shape of You | Ed Sheeran | ÷ (Divide) |
| Blinding Lights | The Weeknd | After Hours |
| Bohemian Rhapsody | Queen | A Night At The Opera |

## 💻 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YourUsername/spotify-liked-songs-extractor.git](https://github.com/YourUsername/spotify-liked-songs-extractor.git)

# Step by step guide to execute

## Create and activate a virtual environment:

python -m venv env
.\env\Scripts\activate

## Install the required dependencies:

pip install -r requirements.txt

## Set up your Spotify Developer App:

Go to the Spotify Developer Dashboard and create a new app.

Set the Redirect URI to http://127.0.0.1:8888/callback.

## Create a .env file in the root directory and add your credentials:

Plaintext
SPOTIPY_CLIENT_ID=your_client_id_here
SPOTIPY_CLIENT_SECRET=your_client_secret_here
SPOTIPY_REDIRECT_URI=[http://127.0.0.1:8888/callback](http://127.0.0.1:8888/callback)

## Run the script:

python extract_songs.py