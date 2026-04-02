# autodetailing-reader

Personal read-only research tool that fetches public posts from Reddit communities related to auto detailing and pet accessories.

## Purpose

I run small e-commerce stores selling auto detailing accessories and cat products. This tool helps me stay informed about:
- Product recommendations and reviews from real users
- Common problems and pain points enthusiasts discuss
- Trends and new products mentioned in communities

## What it does

- Reads public posts and comments from a small number of subreddits
- Saves summaries locally for personal review
- Runs once or twice per day on a home server

## What it does NOT do

- Does not post, comment, or reply
- Does not vote on anything
- Does not send messages
- Does not scrape user data
- Does not interact with Reddit in any way beyond reading public content

## Subreddits monitored

- r/AutoDetailing
- r/Detailing
- r/DetailingWorld
- r/cats
- r/CatAdvice

## Technical details

- Python 3.12+
- Uses [PRAW](https://praw.readthedocs.io/) (Python Reddit API Wrapper)
- ~50-100 API calls per day
- Credentials stored in environment variables (never in code)

## Setup

```bash
pip install praw
cp .env.example .env
# Edit .env with your Reddit API credentials
python reader.py
```

## License

MIT
