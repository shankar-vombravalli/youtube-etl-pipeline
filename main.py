# Databricks notebook source
import logging
from datetime import datetime
from config import CHANNEL_ID
from youtube_api import YouTubeExtractor
from database.db_manager import Database
from database.merge_queries import transform_data
from datalake.datalake_manager import DataLake
from utils.helper import Helper


logging.basicConfig(

    filename="youtube.log",

    level=logging.INFO,

    format="%(asctime)s - %(levelname)s - %(message)s"

)


def main():

    start_time = datetime.now()

    stage = "START"

    try:

        logging.info("Starting YouTube Data Extraction")

        # ==========================
        # CREATE TABLES
        # ==========================

        stage = "CREATE TABLES"

        Database.create_tables()

        # ==========================
        # TRUNCATE STAGING TABLES
        # ==========================

        stage = "TRUNCATE TABLES"

        Database.truncate_staging_tables()

        # ==========================
        # EXTRACTION
        # ==========================

        stage = "EXTRACTION"

        extractor = YouTubeExtractor(CHANNEL_ID)

        last_state = Database.get_last_state()

        channel_data, playlist_data, video_data, latest_date = (extractor.extract_all_data(last_state))

        records_count = len(video_data)

        # ==========================
        # LANDING
        # ==========================

        stage = "LANDING"

        DataLake.save_landing(channel_data,playlist_data,video_data)

        # ==========================
        # DATABASE LOAD
        # ==========================

        stage = "DATABASE"

        Database.load_channel(channel_data)

        Database.load_playlists(playlist_data)

        Database.load_videos(video_data)

        # ==========================
        # TRANSFORMATION
        # ==========================

        stage = "TRANSFORMATION"

        transform_data()

        # ==========================
        # RELEASE
        # ==========================

        stage = "RELEASE"

        DataLake.save_release(channel_data,playlist_data,video_data)

        # ==========================
        # PIPELINE STATE
        # ==========================

        stage = "STATE"

        if latest_date:

            Database.update_state(latest_date)

        end_time = datetime.now()

        Database.update_pipeline_state(

            latest_date=latest_date,

            status="SUCCESS",

            records_count=records_count,

            start_time=start_time,

            end_time=end_time

        )

        # ==========================
        # EMAIL
        # ==========================

        stage = "EMAIL"

        body = Helper.generate_workflow_html(

            status="SUCCESS",

            stage=stage,

            start_time=start_time,

            end_time=end_time,

            records_count=records_count

        )

        Helper.send_email(subject="YouTube ETL Pipeline - SUCCESS",body=body)

        # ==========================
        # AUDIT
        # ==========================

        Database.insert_pipeline_audit(

            status="SUCCESS",

            stage=stage,

            records_count=records_count,

            start_time=start_time,

            end_time=end_time

        )

        logging.info("Pipeline Completed Successfully")

    except Exception as error:

        logging.error(

            error

        )

        end_time = datetime.now()

        Database.update_pipeline_state(

            latest_date=None,

            status="FAILED",

            records_count=0,

            start_time=start_time,

            end_time=end_time

        )

        # ==========================
        # FAILURE EMAIL
        # ==========================

        body = Helper.generate_workflow_html(

            status="FAILED",

            stage=stage,

            start_time=start_time,

            end_time=end_time,

            records_count=0,

            error=str(error)

        )

        Helper.send_email(subject="YouTube ETL Pipeline - FAILED",body=body)

        # ==========================
        # AUDIT
        # ==========================

        Database.insert_pipeline_audit(

            status="FAILED",

            stage=stage,

            records_count=0,

            start_time=start_time,

            end_time=end_time,

            error_message=str(error)

        )

        raise


if __name__ == "__main__":

    main()