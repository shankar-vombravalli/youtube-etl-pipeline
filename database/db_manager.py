# Databricks notebook source
import logging
import psycopg2

from config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)


class Database:

    # ==========================
    # DATABASE CONNECTION
    # ==========================

    @staticmethod
    def get_connection():

        try:

            connection = psycopg2.connect(

                host=DB_HOST,

                port=DB_PORT,

                database=DB_NAME,

                user=DB_USER,

                password=DB_PASSWORD

            )

            logging.info("Database Connected Successfully")

            return connection

        except Exception as error:

            logging.error(error)

            raise

    @staticmethod
    def get_cursor():

        connection = Database.get_connection()

        cursor = connection.cursor()

        return connection, cursor

    @staticmethod
    def close_connection(
        connection,
        cursor
    ):

        connection.commit()

        cursor.close()

        connection.close()

        logging.info(
            "Database Connection Closed Successfully"
        )

    # ==========================
    # CREATE TABLES
    # ==========================

    @staticmethod
    def create_tables():

        connection, cursor = Database.get_cursor()

        try:

            with open("database/schema.sql","r",encoding="utf-8") as file:

                cursor.execute(
                    file.read()
                )

            logging.info("Tables Created Successfully")

        finally:

            Database.close_connection(connection,cursor)

    # ==========================
    # TRUNCATE TABLES
    # ==========================

    @staticmethod
    def truncate_staging_tables():

        connection, cursor = Database.get_cursor()

        try:

            cursor.execute("""

                TRUNCATE TABLE

                    staging.channel2,

                    staging.playlists2,

                    staging.videos2;

            """)

            logging.info("Staging Tables Truncated Successfully")

        finally:

            Database.close_connection(connection,cursor)

    # ==========================
    # LOAD CHANNEL
    # ==========================

    @staticmethod
    def load_channel(data):

        connection, cursor = Database.get_cursor()

        query = """

            INSERT INTO staging.channel2(
                channel_id,
                channel_title,
                description,
                subscribers,
                views,
                video_count)

            VALUES(%s,%s,%s,%s,%s,%s)"""

        try:

            for row in data:

                cursor.execute(query,(row["channel_id"],row["channel_title"],row["description"],row["subscribers"],row["views"],row["video_count"]))

            logging.info("Channel Loaded")

        finally:

            Database.close_connection(connection,cursor)

    # ==========================
    # LOAD PLAYLISTS
    # ==========================

    @staticmethod
    def load_playlists(data):

        connection, cursor = Database.get_cursor()

        query = """

            INSERT INTO staging.playlists2(
                playlist_id,
                playlist_title,
                video_count)

            VALUES(%s,%s,%s)"""

        try:

            for row in data:

                cursor.execute(query,(row["playlist_id"],row["playlist_title"],row["video_count"]))

            logging.info("Playlists Loaded")

        finally:

            Database.close_connection(connection,cursor)

    # ==========================
    # LOAD VIDEOS
    # ==========================

    @staticmethod
    def load_videos(data):

        connection, cursor = Database.get_cursor()

        query = """

            INSERT INTO staging.videos2(

                video_id,
                video_title,
                description,
                published_at,
                channel_id,
                channel_title,
                category_id,
                tags,
                duration,
                made_for_kids,
                view_count,
                like_count,
                comment_count)

            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

        try:

            for row in data:

                cursor.execute(query,(
                        row["video_id"],
                        row["video_title"],
                        row["description"],
                        row["published_at"],
                        row["channel_id"],
                        row["channel_title"],
                        row["category_id"],
                        row["tags"],
                        row["duration"],
                        row["made_for_kids"],
                        row["view_count"],
                        row["like_count"],
                        row["comment_count"]))

            logging.info("Videos Loaded")

        finally:

            Database.close_connection(connection,cursor)

    # ==========================
    # GET LAST STATE
    # ==========================

    @staticmethod
    def get_last_state():

        connection, cursor = Database.get_cursor()

        try:

            cursor.execute("""

                SELECT

                    last_published_at

                FROM public.pipeline_state

                WHERE pipeline_name = 'youtube_etl'

            """)

            row = cursor.fetchone()

            if row:

                return row[0]

            return None

        finally:

            Database.close_connection(
                connection,
                cursor
            )

    # ==========================
    # UPDATE STATE
    # ==========================

    @staticmethod
    def update_state(last_date):

        connection, cursor = Database.get_cursor()

        try:

            cursor.execute("""

                INSERT INTO public.pipeline_state(

                    pipeline_name,
                    last_published_at

                )

                VALUES('youtube_etl',%s)

                ON CONFLICT(pipeline_name)

                DO UPDATE SET

                last_published_at = EXCLUDED.last_published_at""",(last_date,))

        finally:

            Database.close_connection(connection,cursor)

    # ==========================
    # PIPELINE STATE
    # ==========================

    @staticmethod
    def update_pipeline_state(

        latest_date,
        status,
        records_count,
        start_time,
        end_time

    ):

        connection, cursor = Database.get_cursor()

        try:

            cursor.execute("""

                INSERT INTO public.pipeline_state(

                    pipeline_name,
                    last_published_at,
                    last_run_start,
                    last_run_end,
                    status,
                    records_processed

                )

                VALUES('youtube_etl',%s,%s,%s,%s,%s)

                ON CONFLICT(pipeline_name)

                DO UPDATE SET

                    last_published_at =EXCLUDED.last_published_at,

                    last_run_start =EXCLUDED.last_run_start,

                    last_run_end =EXCLUDED.last_run_end,

                    status =EXCLUDED.status,

                    records_processed =EXCLUDED.records_processed""",

            (latest_date,start_time,end_time,status,records_count))

        finally:

            Database.close_connection(connection,cursor)

    # ==========================
    # AUDIT TABLE
    # ==========================

    @staticmethod
    def insert_pipeline_audit(

        status,
        stage,
        records_count,
        start_time,
        end_time,
        error_message=None

    ):

        connection, cursor = Database.get_cursor()

        try:

            cursor.execute("""

                INSERT INTO pipeline_audit(

                    pipeline_name,
                    status,
                    stage,
                    records_count,
                    start_time,
                    end_time,
                    error_message

                )

                VALUES(%s,%s,%s,%s,%s,%s,%s)""",

            ("youtube_etl",status,stage,records_count,start_time,end_time,error_message))

        finally:

            Database.close_connection(connection,cursor)