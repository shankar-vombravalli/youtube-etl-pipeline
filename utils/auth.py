# Databricks notebook source
import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from urllib.parse import urlencode
import requests

from config import (
    CLIENT_ID,
    CLIENT_SECRET,
    REDIRECT_URI
)


AUTH_URL = "https://accounts.google.com/o/oauth2/auth"

TOKEN_URL = "https://oauth2.googleapis.com/token"


def get_authorization_code():

    params = {

        "client_id": CLIENT_ID,

        "redirect_uri": REDIRECT_URI,

        "response_type": "code",

        "scope": "https://www.googleapis.com/auth/youtube.readonly",

        "access_type": "offline",

        "prompt": "consent"

    }

    auth_url = AUTH_URL + "?" + urlencode(params)

    print("\nOpen this URL in your browser:\n")

    print(auth_url)

    print("\nAfter login, copy the code from the URL.\n")


def generate_tokens():

    auth_code = input(

        "Paste authorization code: "

    )

    payload = {

        "client_id": CLIENT_ID,

        "client_secret": CLIENT_SECRET,

        "code": auth_code,

        "redirect_uri": REDIRECT_URI,

        "grant_type": "authorization_code"

    }

    response = requests.post(

        TOKEN_URL,

        data=payload

    )

    tokens = response.json()

    print("\nAccess Token:\n")

    print(

        tokens.get(
            "access_token"
        )

    )

    print("\nRefresh Token:\n")

    print(

        tokens.get(
            "refresh_token"
        )

    )


if __name__ == "__main__":

    get_authorization_code()

    input(

        "\nPress Enter after copying the authorization code..."
    )

    generate_tokens()