# Databricks notebook source
import logging

from database.db_manager import Database


def transform_data():

    connection,cursor=Database.get_cursor()
    

    # ==========================
    # Channel
    # ==========================

    cursor.execute("""

        INSERT INTO public.channel2(channel_id,channel_title,description,subscribers,views,video_count)

        SELECT channel_id,channel_title,description,subscribers,views,video_count FROM staging.channel2
        
        ON CONFLICT(channel_id)

        DO UPDATE SET

            channel_title = EXCLUDED.channel_title,
            description = EXCLUDED.description,
            subscribers = EXCLUDED.subscribers,
            views = EXCLUDED.views,
            video_count = EXCLUDED.video_count;

    """)

    # ==========================
    # Playlists
    # ==========================

    cursor.execute("""

        INSERT INTO public.playlists2(playlist_id,playlist_title,video_count)

        SELECT playlist_id,playlist_title,video_count FROM staging.playlists2

        ON CONFLICT(playlist_id)

        DO UPDATE SET

            playlist_title = EXCLUDED.playlist_title,
            video_count = EXCLUDED.video_count;

    """)

    # ==========================
    # Videos
    # ==========================

    cursor.execute("""

        INSERT INTO public.videos2(video_id,video_title,description,published_at,channel_id,channel_title,category_id,tags,duration,made_for_kids,
            view_count,like_count,comment_count)

        SELECT video_id,video_title,description,published_at,channel_id,channel_title,category_id,tags,
            duration,made_for_kids,view_count,like_count,comment_count FROM staging.videos2

        ON CONFLICT(video_id)

        DO UPDATE SET

            video_title = EXCLUDED.video_title,
            description = EXCLUDED.description,
            published_at = EXCLUDED.published_at,
            channel_id = EXCLUDED.channel_id,
            channel_title = EXCLUDED.channel_title,
            category_id = EXCLUDED.category_id,
            tags = EXCLUDED.tags,
            duration = EXCLUDED.duration,
            
            made_for_kids = EXCLUDED.made_for_kids,
            view_count = EXCLUDED.view_count,
            like_count = EXCLUDED.like_count,
            comment_count = EXCLUDED.comment_count;

    """)

    # ==========================
    # Clear Staging Tables
    # ==========================

    cursor.execute("TRUNCATE TABLE staging.channel2;")
    cursor.execute("TRUNCATE TABLE staging.playlists2;")
    cursor.execute("TRUNCATE TABLE staging.videos2;")

    Database.close_connection(connection ,cursor)

    logging.info("Transformation Completed Successfully")


if __name__ == "__main__":

    transform_data()