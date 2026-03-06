from youtube_comment_downloader import YoutubeCommentDownloader
import pandas as pd

def scrape_comments(video_url, limit=500):

    downloader = YoutubeCommentDownloader()
    comments = downloader.get_comments_from_url(video_url)

    data = []

    for i,comment in enumerate(comments):

        data.append({
            "author": comment["author"],
            "comment": comment["text"],
            "likes": comment["votes"],
            "time": comment["time"]
        })

        if i >= limit:
            break

    df = pd.DataFrame(data)

    return df