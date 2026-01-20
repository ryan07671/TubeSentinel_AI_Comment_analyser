import googleapiclient.discovery
import pandas as pd

def save_comments_to_csv(api_key, video_id):
    """
    Fetches all top-level comments for a given YouTube video and saves them to a CSV file.
    """
    api_service_name = "youtube"
    api_version = "v3"
    
    # Create a YouTube API service object
    youtube = googleapiclient.discovery.build(
        api_service_name, api_version, developerKey=api_key)

    # Initial request to get the first page of comments
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=100, # Max allowed per page is 100
        textFormat="plainText"
    )
    
    print(f"--- Fetching comments for Video ID: {video_id} ---")
    
    all_comments = []
    comment_count = 0

    try:
        # Loop through all pages of comments
        while request:
            response = request.execute()

            for item in response['items']:
                comment_count += 1
                if comment_count % 100 == 0:
                    print(f"Fetched {comment_count} comments...")

                snippet = item['snippet']['topLevelComment']['snippet']
                
                # Store the essential comment data in a dictionary
                all_comments.append({
                    'author': snippet['authorDisplayName'],
                    'published_at': snippet['publishedAt'],
                    'like_count': snippet['likeCount'],
                    'comment_text': snippet['textDisplay']
                })
                
            # Check if there is a next page of comments
            if 'nextPageToken' in response:
                request = youtube.commentThreads().list_next(request, response)
            else:
                request = None # End of comments

        print(f"\n--- Finished fetching a total of {len(all_comments)} comments. ---")

        if all_comments:
            # Create a pandas DataFrame and save it to a CSV file
            df = pd.DataFrame(all_comments)
            output_filename = f"youtube_comments_{video_id}.csv"
            
            # encoding='utf-8-sig' helps Excel open files with emojis correctly
            df.to_csv(output_filename, index=False, encoding='utf-8-sig')
            
            print(f"✅ Comments successfully saved to '{output_filename}'")
        else:
            print("No comments were found to save.")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    # --- CONFIGURATION ---
    # 1. Replace with your actual API key
    MY_API_KEY = "your api key" 
    
    # 2. The ID of the video you want to get comments from
    TARGET_VIDEO_ID = "A0ersNKm5hE" 

    save_comments_to_csv(api_key=MY_API_KEY, video_id=TARGET_VIDEO_ID)
    