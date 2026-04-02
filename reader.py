"""
autodetailing-reader — Personal read-only Reddit research tool.
Fetches top posts from auto detailing and pet communities.
Does NOT post, comment, vote, or interact in any way.
"""

import os
import praw
import json
from datetime import datetime, timezone

# Load credentials from environment variables
reddit = praw.Reddit(
    client_id=os.environ["REDDIT_CLIENT_ID"],
    client_secret=os.environ["REDDIT_CLIENT_SECRET"],
    username=os.environ["REDDIT_USERNAME"],
    password=os.environ["REDDIT_PASSWORD"],
    user_agent="autodetailing-reader/1.0 (by /u/Stelian99)",
)

# Read-only mode — disable any write operations
reddit.read_only = True

SUBREDDITS = [
    "AutoDetailing",
    "Detailing",
    "DetailingWorld",
    "cats",
    "CatAdvice",
]

POSTS_PER_SUBREDDIT = 10


def fetch_subreddit(subreddit_name):
    """Fetch hot posts from a subreddit. Read-only."""
    subreddit = reddit.subreddit(subreddit_name)
    posts = []

    for post in subreddit.hot(limit=POSTS_PER_SUBREDDIT):
        posts.append({
            "title": post.title,
            "score": post.score,
            "url": post.url,
            "permalink": f"https://reddit.com{post.permalink}",
            "num_comments": post.num_comments,
            "created_utc": datetime.fromtimestamp(
                post.created_utc, tz=timezone.utc
            ).isoformat(),
            "selftext": post.selftext[:500] if post.selftext else "",
        })

    return posts


def main():
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H%M")
    results = {}

    for sub in SUBREDDITS:
        print(f"Fetching r/{sub}...")
        try:
            results[sub] = fetch_subreddit(sub)
            print(f"  Got {len(results[sub])} posts")
        except Exception as e:
            print(f"  Error: {e}")
            results[sub] = []

    # Save to local file
    os.makedirs("output", exist_ok=True)
    output_file = f"output/reddit_{timestamp}.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\nSaved to {output_file}")
    print(f"Total posts: {sum(len(v) for v in results.values())}")


if __name__ == "__main__":
    main()
