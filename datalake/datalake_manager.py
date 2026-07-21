# Databricks notebook source
import os
from datetime import datetime
from utils.helper import Helper


class DataLake:


    @staticmethod
    def create_path(base_folder):

        today = datetime.now()

        path = os.path.join("datalake",base_folder,str(today.year),f"{today.month:02d}",f"{today.day:02d}")


        os.makedirs(path,exist_ok=True)

        return path



    @staticmethod
    def save_landing(channel_data,playlist_data,video_data):


        path = DataLake.create_path("landing")

        Helper.json_to_file(channel_data,os.path.join(path,"channel.json"))

        Helper.json_to_file(playlist_data,os.path.join(path,"playlists.json"))

        Helper.json_to_file(video_data,os.path.join(path,"videos.json"))



    @staticmethod
    def save_release(channel_data,playlist_data,video_data):

        path = DataLake.create_path("release")

        Helper.parquet_file(channel_data,os.path.join(path,"channel.parquet"))

        Helper.parquet_file(playlist_data,os.path.join(path,"playlists.parquet"))

        Helper.parquet_file(video_data,os.path.join(path,"videos.parquet"))