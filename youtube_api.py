# Databricks notebook source
import requests

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from config import (
    CLIENT_ID,
    CLIENT_SECRET,
    REFRESH_TOKEN
)


class YouTubeExtractor:

    BASE_URL = "https://www.googleapis.com/youtube/v3"

    TOKEN_URL = "https://oauth2.googleapis.com/token"

    def __init__(self, channel_id):

        self.channel_id = channel_id

        self.session = self.get_session()

    # ======================================
    # AUTHENTICATION
    # ======================================

    def get_access_token(self):

        payload = {

            "client_id": CLIENT_ID,

            "client_secret": CLIENT_SECRET,

            "refresh_token": REFRESH_TOKEN,

            "grant_type": "refresh_token"

        }

        response = requests.post(

            self.TOKEN_URL,

            data=payload,

            timeout=30

        )

        response.raise_for_status()

        return response.json()["access_token"]

    def get_session(self):

        access_token = self.get_access_token()

        session = requests.Session()

        session.headers.update({

            "Authorization": f"Bearer {access_token}"

        })

        retry = Retry(total=5,connect=5,read=5,backoff_factor=2,
                    status_forcelist=[429,500,502,503,504],
                    allowed_methods=["GET"])

        adapter = HTTPAdapter(max_retries=retry)

        session.mount("https://",adapter)

        return session

    # ======================================
    # CHANNEL API
    # ======================================

    def get_channel_data(self):

        channel_data = []

        response = self.session.get(

            f"{self.BASE_URL}/channels",

            params={"part": "snippet,statistics,contentDetails","id": self.channel_id},

            timeout=30

        )

        response.raise_for_status()

        data = response.json()

        uploads_playlist_id = None

        for item in data.get("items", []):

            uploads_playlist_id = item["contentDetails"]["relatedPlaylists"]["uploads"]

            channel_data.append({

                "channel_title": item["snippet"]["title"],

                "channel_id": item["id"],

                "description": item["snippet"]["description"],

                "subscribers": item["statistics"].get("subscriberCount",0),

                "views": item["statistics"].get("viewCount",0),

                "video_count": item["statistics"].get("videoCount",0)})

        return (channel_data,uploads_playlist_id)

    # ======================================
    # PLAYLIST API
    # ======================================

    def get_playlist_data(self):

        playlist_data = []

        next_page = None

        while True:

            response = self.session.get(

                f"{self.BASE_URL}/playlists",

                params={

                    "part": "snippet,contentDetails",

                    "channelId": self.channel_id,

                    "maxResults": 50,

                    "pageToken": next_page

                },

                timeout=30

            )

            response.raise_for_status()

            data = response.json()

            for item in data.get("items", []):

                playlist_data.append({

                    "playlist_title": item["snippet"]["title"],

                    "playlist_id": item["id"],

                    "video_count": item["contentDetails"]["itemCount"]})

            next_page = data.get(

                "nextPageToken"

            )

            if not next_page:

                break

        return playlist_data

    # ======================================
    # PLAYLIST ITEMS API
    # ======================================

    def get_video_ids(

        self,

        uploads_playlist_id

    ):

        video_ids = []

        next_page = None

        while True:

            response = self.session.get(

                f"{self.BASE_URL}/playlistItems",

                params={

                    "part": "snippet",

                    "playlistId": uploads_playlist_id,

                    "maxResults": 50,

                    "pageToken": next_page

                },

                timeout=30

            )

            response.raise_for_status()

            data = response.json()

            for item in data.get("items", []):

                video_ids.append(

                    item["snippet"]["resourceId"]["videoId"])

            next_page = data.get(

                "nextPageToken"

            )

            if not next_page:

                break

        return video_ids

    # ======================================
    # VIDEOS API
    # ======================================

    def get_video_data(

        self,

        video_ids,

        last_state=None

    ):

        video_data = []

        latest_date = last_state

        for i in range(0,len(video_ids),50):

            ids = ",".join(video_ids[i:i + 50])

            response = self.session.get(f"{self.BASE_URL}/videos",

                params={

                    "part": (

                        "snippet,"
                        "statistics,"
                        "contentDetails,"
                        "status"

                    ),"id": ids},timeout=30)

            response.raise_for_status()

            data = response.json()

            for item in data.get("items",[]):

                snippet = item.get("snippet",{})

                statistics = item.get("statistics",{})

                content = item.get("contentDetails",{})

                status = item.get("status",{})

                published = snippet.get("publishedAt")

                if (last_state and published <= str(last_state)):

                    continue

                if (latest_date is None or published > str(latest_date)):

                    latest_date = published

                video_data.append({"video_id": item.get("id"),

                    "video_title": snippet.get("title"),

                    "description": snippet.get("description"),

                    "published_at": snippet.get("publishedAt"),

                    "channel_id": snippet.get("channelId"),

                    "channel_title": snippet.get("channelTitle"),

                    "category_id": snippet.get("categoryId"),

                    "tags": ",".join(snippet.get("tags",[])),

                    "duration": content.get("duration"),

                    "made_for_kids": status.get("madeForKids"),

                    "view_count": statistics.get("viewCount",0),

                    "like_count": statistics.get("likeCount",0),

                    "comment_count": statistics.get("commentCount",0)

                })

        return (video_data,latest_date)

    # ======================================
    # MAIN EXTRACTION FLOW
    # ======================================

    def extract_all_data(

        self,

        last_state=None

    ):

        channel_data, uploads_playlist_id = (self.get_channel_data())

        playlist_data = (self.get_playlist_data())

        video_ids = (self.get_video_ids(uploads_playlist_id))

        video_data, latest_date = (self.get_video_data(video_ids,last_state))

        return (

            channel_data,

            playlist_data,

            video_data,

            latest_date

        )