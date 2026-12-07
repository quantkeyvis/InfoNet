"""
Fake UGC Generator
==================

Generates fake user-generated content for social media platforms with realistic
metadata, dates, and platform-specific formatting. Reuses a small set of reference
images, videos, and sounds to keep file sizes minimal.

Parameters:
  - look_back_date: ISO-8601 date string. All generated posts will have dates from look_back_date to now.
  - post_limit: Maximum number of posts to generate.
  - username: The username or handle for the content creator.
  - platform: One of 'x', 'facebook', 'instagram', 'tiktok', 'bluesky'.
"""

import json
import random
import os
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Union

DateInput = Union[str, datetime]


# Platform-specific hashtag collections
PLATFORM_HASHTAGS = {
    "x": ["#news", "#tech", "#world", "#breaking", "#trending", "#important"],
    "facebook": ["#family", "#friends", "#life", "#memories", "#blessed", "#grateful"],
    "instagram": ["#instagood", "#photooftheday", "#picoftheday", "#love", "#beautiful", "#art"],
    "tiktok": ["#foryoupage", "#fyp", "#viral", "#trending", "#creative", "#fun"],
    "bluesky": ["#nostr", "#decentralized", "#web3", "#freedom", "#community"],
}

# Platform-specific content template
CONTENT_TEMPLATES = {
    "x": [
        "Just experienced something amazing! {emotion} 🚀",
        "Hot take: {topic}",
        "Can't stop thinking about {topic}. What do you think?",
        "{topic} is honestly underrated. Change my mind.",
        "Update on {topic}: {emotion}",
    ],
    "facebook": [
        "Such a wonderful day with {emotion}",
        "Loving this {topic} right now!",
        "Can't believe it's been {time_ref} already",
        "Grateful for {topic} in my life",
        "Memories with {emotion}",
    ],
    "instagram": [
        "Living my best life {emotion}",
        "Golden hour {emotion}",
        "{topic} vibes {emotion}",
        "Feeling {emotion}",
        "{topic} {emotion}",
    ],
    "tiktok": [
        "POV: {topic}",
        "{emotion} energy",
        "When you {topic}",
        "me trying to {topic}",
        "nobody: {topic}",
    ],
    "bluesky": [
        "just posted about {topic}",
        "{emotion} about {topic}",
        "thoughts on {topic}?",
        "{topic} should be more popular",
        "unpopular opinion: {topic}",
    ],
}

EMOTIONS = ["amazing", "blessed", "grateful", "happy", "excited", "inspired", "peaceful"]
TOPICS = ["life", "art", "music", "travel", "food", "tech", "gaming", "creativity", "nature", "people"]
TIME_REFS = ["this year", "this month", "today", "this week"]

# Available reference media files (index cycling)
REFERENCE_MEDIA = {
    "images": ["images/ref_image_01.jpg", "images/ref_image_02.jpg", "images/ref_image_03.jpg"],
    "videos": ["videos/ref_video_01.mp4", "videos/ref_video_02.mp4"],
    "sounds": ["sounds/ref_sound_01.mp3", "sounds/ref_sound_02.mp3"],
}


def parse_date(date_input: DateInput) -> datetime:
    """Convert ISO-8601 string or datetime object into a datetime."""
    if isinstance(date_input, datetime):
        return date_input
    return datetime.fromisoformat(date_input)


def generate_random_date(start_date: datetime, end_date: datetime) -> datetime:
    """Generate a random datetime between start_date and end_date."""
    time_delta = end_date - start_date
    random_seconds = random.randint(0, int(time_delta.total_seconds()))
    return start_date + timedelta(seconds=random_seconds)


def get_media_for_index(index: int, media_type: str) -> str:
    """
    Get a reference media filename for the given index, cycling through available media.
    This ensures we reuse the same small set of reference files.
    """
    media_list = REFERENCE_MEDIA.get(media_type, [])
    if not media_list:
        return None
    return media_list[index % len(media_list)]


def generate_fake_post(username: str, platform: str, post_index: int, post_date: datetime) -> Dict[str, Any]:
    """Generate a single fake post with platform-specific formatting."""
    emotion = random.choice(EMOTIONS)
    topic = random.choice(TOPICS)
    time_ref = random.choice(TIME_REFS)

    # Choose a template and fill placeholders
    template = random.choice(CONTENT_TEMPLATES.get(platform, CONTENT_TEMPLATES["x"]))
    content = template.format(
        emotion=emotion,
        topic=topic,
        time_ref=time_ref
    )

    # Add platform-specific hashtags
    hashtags = random.sample(PLATFORM_HASHTAGS.get(platform, []), k=min(3, len(PLATFORM_HASHTAGS.get(platform, []))))
    content_with_tags = f"{content} {' '.join(hashtags)}"

    # Determine which media to attach (cycling through indices)
    post = {
        "post_id": f"{username}_{post_index}_{post_date.timestamp()}",
        "username": username,
        "platform": platform,
        "created_at": post_date.isoformat(),
        "content": content_with_tags,
        "likes": random.randint(5, 5000),
        "shares": random.randint(0, 500),
        "comments": random.randint(0, 200),
    }

    # Add media based on platform conventions
    if platform == "instagram":
        post["image"] = get_media_for_index(post_index, "images")
    elif platform == "tiktok":
        post["video"] = get_media_for_index(post_index, "videos")
        post["sound"] = get_media_for_index(post_index, "sounds")
    elif platform == "x":
        if random.choice([True, False]):
            post["image"] = get_media_for_index(post_index, "images")
    elif platform == "bluesky":
        if random.choice([True, False]):
            post["image"] = get_media_for_index(post_index, "images")

    return post


def generate_fake_ugc(
    look_back_date: DateInput,
    post_limit: int,
    username: str,
    platform: str
) -> List[Dict[str, Any]]:
    """
    Generate a list of fake UGC posts.

    Parameters:
        look_back_date: Start date (ISO-8601 string or datetime).
        post_limit: Maximum number of posts to generate.
        username: Username or handle for the creator.
        platform: One of x, facebook, instagram, tiktok, bluesky.

    Returns:
        List of fake post dictionaries with dates, content, media references, and engagement metrics.
    """
    if platform.lower() not in CONTENT_TEMPLATES:
        raise ValueError(f"Unsupported platform: {platform}")

    start_date = parse_date(look_back_date)
    end_date = datetime.now()

    posts = []
    for i in range(post_limit):
        random_date = generate_random_date(start_date, end_date)
        post = generate_fake_post(username, platform.lower(), i, random_date)
        posts.append(post)

    # Sort by date descending (newest first)
    posts.sort(key=lambda p: p["created_at"], reverse=True)
    return posts


if __name__ == "__main__":
    # Example usage: Generate 10 fake Instagram posts from the past 3 months
    fake_posts = generate_fake_ugc(
        look_back_date="2026-02-25T00:00:00",
        post_limit=10,
        username="example_creator",
        platform="instagram"
    )

    # Save to JSON file on desktop
    output_file = os.path.join(os.path.expanduser("~"), "Desktop", "generated_ugc.json")
    with open(output_file, "w") as f:
        json.dump(fake_posts, f, indent=2)

    print(f"Generated {len(fake_posts)} fake posts and saved to {output_file}")
    print("\nSample post:")
    print(json.dumps(fake_posts[0], indent=2))
