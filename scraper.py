from googleapiclient.discovery import build
import pandas as pd

API_KEY = "AIzaSyC18cFF8ghfmxXf5S_fVKoSslpjPi8lYrA"
VIDEO_ID = "NX5AZH9H0U0"   

print("Script mulai jalan...")

youtube = build("youtube", "v3", developerKey=API_KEY)

def get_comments(video_id):
    comments = []

    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=100,
        textFormat="plainText"
    )

    while request:
        response = request.execute()

        for item in response["items"]:
            comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            comments.append(comment)

        request = youtube.commentThreads().list_next(request, response)
        

    return comments


if __name__ == "__main__":
    comments = get_comments(VIDEO_ID)

    df = pd.DataFrame(comments, columns=["comment"])
    df.to_csv("comments.csv", index=False)

    print(f"✅ Berhasil ambil {len(comments)} komentar")