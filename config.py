# Databricks notebook source
import os
from dotenv import load_dotenv

load_dotenv()


# OAuth Credentials
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# One-time authorization code
AUTHORIZATION_CODE = os.getenv("AUTHORIZATION_CODE")

# Tokens
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
REFRESH_TOKEN = os.getenv("REFRESH_TOKEN")

CHANNEL_ID = os.getenv("CHANNEL_ID")

EMAIL_ID=os.getenv("EMAIL_ID")
EMAIL_PASSWORD=os.getenv("EMAIL_PASSWORD")
RECEIVER_EMAIL=os.getenv("RECEIVER_EMAIL")




