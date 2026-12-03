# Fake UGC Generator - Design Document

## Overview

The Fake UGC Generator creates realistic but entirely fabricated social media content for testing, development, or demonstration purposes. It accepts a date range, post count, username, and platform, then generates posts with platform-specific formatting, metadata, and engagement metrics.

## Core Features

- **Platform-aware content generation**: Posts are tailored to the platform (X, Facebook, Instagram, TikTok, Bluesky).
- **Random date distribution**: Posts are scattered randomly across the date range.
- **Media reuse**: A small set of reference images, videos, and sounds are cycled through to keep footprint small.
- **Realistic engagement metrics**: Each post includes random likes, shares, and comment counts.
- **Hashtagging**: Platform-specific hashtags are added to match platform conventions.

## Input Parameters

| Parameter | Type | Example | Notes |
|-----------|------|---------|-------|
| `look_back_date` | str or datetime | "2026-02-25T00:00:00" | Start of date range. Posts will range from this date to now. |
| `post_limit` | int | 10 | Maximum number of posts to generate. |
| `username` | str | "example_creator" | Username or handle for the creator. |
| `platform` | str | "instagram" | One of: x, facebook, instagram, tiktok, bluesky. |

## Output Structure

Each post is a dictionary with:

```json
{
  "post_id": "example_creator_0_1234567890.123",
  "username": "example_creator",
  "platform": "instagram",
  "created_at": "2026-03-10T14:23:45",
  "content": "Living my best life amazing #instagood #photooftheday #love",
  "likes": 2456,
  "shares": 123,
  "comments": 87,
  "image": "ref_image_01.jpg"
}
```

Platform-specific fields:
- **Instagram**: Always includes `image`
- **TikTok**: Always includes `video` and `sound`
- **X / Bluesky**: Randomly includes `image`
- **Facebook**: No media (typical for text-focused posts)

## Platform Content Strategy

### X (Twitter)
- Short, opinion-driven or news-focused content
- Hashtags: #news, #tech, #trending
- Occasional images

### Facebook
- Longer, personal narrative
- Hashtags: #family, #grateful, #memories
- No media

### Instagram
- Short, visual-focused captions
- Hashtags: #instagood, #photooftheday, #beautiful
- Always includes image

### TikTok
- Short, trendy format ("POV:", "me trying to", etc.)
- Hashtags: #foryoupage, #viral, #trending
- Always includes video and sound

### Bluesky
- Medium-form, decentralization-focused
- Hashtags: #nostr, #web3, #decentralized
- Randomly includes image

## Media Reference System

Reference media files are stored in three categories:
- **Images**: `ref_image_01.jpg`, `ref_image_02.jpg`, `ref_image_03.jpg`
- **Videos**: `ref_video_01.mp4`, `ref_video_02.mp4`
- **Sounds**: `ref_sound_01.mp3`, `ref_sound_02.mp3`

The `get_media_for_index()` function cycles through these using modulo arithmetic. Post 0 gets media[0], post 3 gets media[0], post 6 gets media[0], etc.

This ensures:
- Minimal file duplication
- Deterministic media assignment (same post index always gets same media)
- Easy scaling without storage bloat

## Date Distribution

Posts are randomly distributed across the date range using `generate_random_date()`:
1. Convert `look_back_date` to datetime.
2. Calculate time delta between start and now.
3. Pick a random number of seconds within that delta.
4. Return start + random seconds.

Posts are then sorted by creation date (newest first) in the output.

## Content Generation Logic

Each post is created by:
1. Randomly selecting an emotion and topic from predefined lists.
2. Choosing a platform-specific template (e.g., "POV: {topic}" for TikTok).
3. Filling in template placeholders.
4. Appending 2–3 random, platform-specific hashtags.
5. Generating random engagement metrics.

This ensures variety while maintaining platform-appropriate tone and style.

## Engagement Metrics

- **Likes**: 5–5,000 (realistic distribution)
- **Shares**: 0–500
- **Comments**: 0–200

These can be adjusted in the script to match specific campaign profiles.

## Usage Example

```python
from fake_ugc_generator import generate_fake_ugc

posts = generate_fake_ugc(
    look_back_date="2026-02-25T00:00:00",
    post_limit=15,
    username="travel_blogger",
    platform="instagram"
)

# Posts are returned as a list sorted by date (newest first)
for post in posts:
    print(f"{post['username']}: {post['content']}")
```

## Limitations & Potential Enhancements

- **No real media**: Reference files are placeholders. In production, use real sample images/videos.
- **Single username per call**: Modify to batch multiple usernames.
- **No comments/replies**: Only top-level posts are generated.
- **Simple date distribution**: Could be weighted to match real posting patterns.
- **No follower/influencer simulation**: All posts have same engagement range.
- **No API integration**: This is file-based only. Could be extended to mock API endpoints.

## File Organization

```
Desktop/
├── fake_ugc_generator.py      # Main script
├── fake_ugc_design.md         # This document
├── fake_ugc_readme.md         # User guide
├── ref_image_01.jpg           # Reference image (placeholder)
├── ref_image_02.jpg
├── ref_image_03.jpg
├── ref_video_01.mp4           # Reference video (placeholder)
├── ref_video_02.mp4
├── ref_sound_01.mp3           # Reference sound (placeholder)
└── ref_sound_02.mp3
```

The script looks for these reference files in the same directory.
