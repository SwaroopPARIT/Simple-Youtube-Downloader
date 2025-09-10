import yt_dlp

def download_youtube_video(url, path=r"D:\OneDrive\Downloads"):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # Select highest video + audio or fallback to best
        'outtmpl': f'{path}/%(title)s.%(ext)s',  # Save with title as filename
        'merge_output_format': 'mp4',            # Merge into mp4 format if needed
        'noplaylist': True,                      # Avoid downloading playlists
        'quiet': False                           # Show output details
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("Downloading at highest resolution...")
            ydl.download([url])
            print(f"Download completed! Saved to {path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    video_url = input("Enter YouTube video link (full or share): ")
    download_youtube_video(video_url)
