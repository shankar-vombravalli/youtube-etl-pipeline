# YouTube ETL Pipeline with PostgreSQL and Data Lake

## Project Overview

This project extracts data from the YouTube Data API, stores the raw data in a data lake, loads the data into PostgreSQL, performs transformations, and sends email notifications about pipeline execution.

The pipeline follows the ETL process:

**Extract → Transform → Load**

---

# Features

* Extract channel, playlist, and video data from YouTube.
* OAuth 2.0 authentication using Google APIs.
* Incremental data loading using a state keeper.
* Store raw data in the Data Lake (Landing Layer).
* Store transformed data in the Data Lake (Release Layer).
* Load data into PostgreSQL.
* Maintain pipeline audit and state tables.
* Automatic email alerts for success and failure.
* Power BI integration for dashboard creation.
* Retry mechanism for API failures.

---

# Project Structure

```text
new_youtube_extraction/

├── main.py
├── config.py
├── youtube_client.py
├── extractor.py
├── datalake_manager.py
├── email_alert.py
├── requirements.txt
├── .env.example

├── utils/
│   ├── auth.py
│   └── helper.py

├── database/
│   ├── database1.py
│   ├── merge_queries.py
│   └── schema.sql

├── datalake/
│   ├── landing/
│   └── release/

└── logs/
```

---

# Pipeline Workflow

```text
YouTube API
      ↓
OAuth Authentication
      ↓
youtube_client.py
      ↓
extractor.py
      ↓
Landing Layer (JSON)
      ↓
PostgreSQL Staging Tables
      ↓
Transformation
      ↓
Public Tables
      ↓
Release Layer (Parquet)
      ↓
State Keeper
      ↓
Pipeline Audit
      ↓
Email Alert
      ↓
Power BI Dashboard
```

---

# Data Lake Architecture

## Landing Layer

Stores raw API responses.

```text
datalake/landing/

YYYY/
 └── MM/
      └── DD/
           ├── channel.json
           ├── playlists.json
           └── videos.json
```

## Release Layer

Stores transformed data in Parquet format.

```text
datalake/release/

YYYY/
 └── MM/
      └── DD/
           ├── channel.parquet
           ├── playlists.parquet
           └── videos.parquet
```

---

# Setup Instructions

## Clone the project

```bash
git clone <repository-url>
cd new_youtube_extraction
```

## Create a virtual environment

```bash
python -m venv venv
```

## Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file and add:

```env
CLIENT_ID=
CLIENT_SECRET=
REDIRECT_URI=

AUTHORIZATION_CODE=
ACCESS_TOKEN=
REFRESH_TOKEN=

CHANNEL_ID=

DB_HOST=
DB_PORT=
DB_NAME=
DB_USER=
DB_PASSWORD=

EMAIL_ID=
EMAIL_PASSWORD=
RECEIVER_EMAIL=
```

---

# Run OAuth Authentication

```bash
python utils/auth.py
```

Copy the generated refresh token and update the `.env` file.

---

# Run the Pipeline

```bash
python main.py
```

or

```bash
run_pipeline.bat
```

---

# Technologies Used

* Python
* PostgreSQL
* YouTube Data API v3
* Pandas
* Requests
* OAuth 2.0
* Parquet
* SMTP
* Power BI

---


