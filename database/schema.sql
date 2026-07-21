CREATE SCHEMA IF NOT EXISTS staging;

----------------------------------------------------
-- STAGING TABLES
----------------------------------------------------

CREATE TABLE IF NOT EXISTS staging.channel2(

    channel_id VARCHAR(100) PRIMARY KEY,

    channel_title TEXT,

    description TEXT,

    subscribers BIGINT,

    views BIGINT,

    video_count INTEGER

);

CREATE TABLE IF NOT EXISTS staging.playlists2(

    playlist_id VARCHAR(100) PRIMARY KEY,

    playlist_title TEXT,

    video_count INTEGER

);

CREATE TABLE IF NOT EXISTS staging.videos2(

    video_id VARCHAR(100) PRIMARY KEY,

    video_title TEXT,

    description TEXT,

    published_at TIMESTAMP,

    channel_id VARCHAR(100),

    channel_title TEXT,

    category_id INTEGER,

    tags TEXT,


    duration VARCHAR(50),

    made_for_kids BOOLEAN,

    view_count BIGINT,

    like_count BIGINT,


    comment_count BIGINT

);

----------------------------------------------------
-- PUBLIC TABLES
----------------------------------------------------

CREATE TABLE IF NOT EXISTS public.channel2(

    channel_id VARCHAR(100) PRIMARY KEY,

    channel_title TEXT,

    description TEXT,

    subscribers BIGINT,

    views BIGINT,

    video_count INTEGER

);

CREATE TABLE IF NOT EXISTS public.playlists2(

    playlist_id VARCHAR(100) PRIMARY KEY,

    playlist_title TEXT,

    video_count INTEGER

);

CREATE TABLE IF NOT EXISTS public.videos2(

    video_id VARCHAR(100) PRIMARY KEY,

    video_title TEXT,

    description TEXT,

    published_at TIMESTAMP,

    channel_id VARCHAR(100),

    channel_title TEXT,

    category_id INTEGER,

    tags TEXT,

    duration VARCHAR(50),


    made_for_kids BOOLEAN,

    view_count BIGINT,

    like_count BIGINT,


    comment_count BIGINT

);


CREATE TABLE IF NOT EXISTS  public.pipeline_state(
    pipeline_name VARCHAR(100) PRIMARY KEY,
    last_published_at TIMESTAMP,
    last_run_start TIMESTAMP,
    last_run_end TIMESTAMP,
    status VARCHAR(20),
    records_processed INTEGER

);