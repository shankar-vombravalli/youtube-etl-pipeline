# Databricks notebook source
import csv
import json
import os
import smtplib
import logging
import pandas as pd

from email.message import EmailMessage

from config import (
    EMAIL_ID,
    EMAIL_PASSWORD,
    RECEIVER_EMAIL
)


class Helper:

    @staticmethod
    def json_to_csv(data, file_name):
        """
        Convert list of dictionaries to CSV.
        """

        if not data:
            return

        with open(file_name,"w",newline="",encoding="utf-8") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=data[0].keys()
            )

            writer.writeheader()

            writer.writerows(data)

    @staticmethod
    def json_to_file(data, file_name):
        """
        Save raw API response as JSON.
        """

        with open(file_name,"w",encoding="utf-8") as file:

            json.dump(data,file,indent=4,ensure_ascii=False)

    @staticmethod
    def parquet_file(data, file_name):
        """
        Save transformed data as parquet.
        """

        if not data:
            return

        df = pd.DataFrame(data)

        df.to_parquet(file_name,index=False)

    @staticmethod
    def create_folder(path):
        """
        Create folder if it does not exist.
        """

        os.makedirs(path,exist_ok=True)

    @staticmethod
    def get_file_size(file_path):
        """
        Get file size in MB.
        """

        size = os.path.getsize(file_path)

        return round(size / (1024 * 1024),2)

    @staticmethod
    def file_exists(file_path):
        """
        Check file exists.
        """

        return os.path.exists(
            file_path
        )

    @staticmethod
    def send_email(subject,body,attachments=None):
        """
        Send email.
        """

        try:

            message = EmailMessage()

            message["From"] = EMAIL_ID

            message["To"] = RECEIVER_EMAIL

            message["Subject"] = subject

            message.add_alternative(body,subtype="html")

            if attachments:

                for file_path in attachments:

                    with open(file_path,"rb") as file:

                        file_data = file.read()

                    message.add_attachment(file_data,maintype="application",subtype="octet-stream",filename=os.path.basename(file_path))

            with smtplib.SMTP("smtp.gmail.com",587) as server:

                server.starttls()

                server.login(EMAIL_ID,EMAIL_PASSWORD)

                server.send_message(
                    message
                )

            logging.info(
                "Email sent successfully"
            )

        except Exception as error:

            logging.error(
                f"Email Error : {error}"
            )

    @staticmethod
    def log_info(message):
        """
        Write info log.
        """

        logging.info(message)

    @staticmethod
    def log_error(message):
        """
        Write error log.
        """

        logging.error(message)

    @staticmethod
    def current_timestamp():
        """
        Current timestamp.
        """

        from datetime import datetime

        return datetime.now()

    @staticmethod
    def create_html_table(data):
        """
        Create HTML table.
        """

        if not data:

            return "<h3>No Data Available</h3>"

        headers = "".join(

            f"<th>{key}</th>"

            for key in data[0].keys()
        )

        rows = ""

        for row in data:

            rows += "<tr>"

            rows += "".join(

                f"<td>{value}</td>"

                for value in row.values()
            )

            rows += "</tr>"

        return f"""

        <html>

        <body>

            <table border="1">

                <tr>

                    {headers}

                </tr>

                {rows}

            </table>

        </body>

        </html>

        """
        
    @staticmethod
    def generate_workflow_html(status,stage,start_time,end_time,records_count,error=None):
        return f"""

    <html>

    <head>

    <style>

        body {{font-family: Arial, sans-serif;}}.box {{

            width: 250px;

            border: 2px solid black;

            padding: 12px;

            text-align: center;

            margin: auto;

            font-weight: bold;

            border-radius: 8px;
        }}

        .arrow {{

            text-align: center;

            font-size: 22px;

            margin: 4px;
        }}

        .success {{

            color: green;

            font-weight: bold;
        }}

        .failed {{

            color: red;

            font-weight: bold;
        }}

        table {{

            border-collapse: collapse;

            width: 70%;

            margin-top: 25px;
        }}

        th, td {{

            border: 1px solid black;

            padding: 10px;

            text-align: left;
        }}

    </style>

    </head>

    <body>

        <h2>YouTube ETL Pipeline Workflow</h2>

        <div class="box">CREATE TABLES</div>

        <div class="arrow">↓</div>

        <div class="box">TRUNCATE TABLES</div>

        <div class="arrow">↓</div>

        <div class="box">EXTRACTION</div>

        <div class="arrow">↓</div>

        <div class="box">LANDING (JSON)</div>

        <div class="arrow">↓</div>

        <div class="box">DATABASE LOAD</div>

        <div class="arrow">↓</div>

        <div class="box">TRANSFORMATION</div>

        <div class="arrow">↓</div>

        <div class="box">RELEASE (PARQUET)</div>

        <div class="arrow">↓</div>

        <div class="box">PIPELINE STATE</div>

        <div class="arrow">↓</div>

        <div class="box">EMAIL ALERT</div>

        <br><br>

        <table>

            <tr>

                <th>Status</th>

                <td class="{status.lower()}">{status}</td>

            </tr>

            <tr>

                <th>Current Stage</th>

                <td>{stage}</td>

            </tr>

            <tr>

                <th>Start Time</th>

                <td>{start_time}</td>

            </tr>

            <tr>

                <th>End Time</th>

                <td>{end_time}</td>

            </tr>

            <tr>

                <th>Records Processed</th>

                <td>{records_count}</td>

            </tr>

            <tr>

                <th>Error</th>

                <td>{error if error else "No Errors"}</td>

            </tr>

        </table>

    </body>

    </html>

    """