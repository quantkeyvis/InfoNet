# Fake UGC Generator - README

Generate fake social media content with realistic metadata, dates, and platform-specific formatting.

## Quick Start

```python
from fake_ugc_generator import generate_fake_ugc

# Generate 20 fake TikTok posts from the past month
posts = generate_fake_ugc(
    look_back_date="2026-04-25T00:00:00",
    post_limit=20,
    username="my_creator_handle",
    platform="tiktok"
)

print(f"Generated {len(posts)} posts")
```

## Parameters

- **look_back_date**: ISO-8601 date string (e.g., `"2026-02-25T00:00:00"`). Posts will be randomly distributed from this date to now.
- **post_limit**: Integer. Number of posts to generate (e.g., 10, 100, 1000).
- **username**: String. The creator's username or handle (e.g., `"travel_blogger"`).
- **platform**: String. One of: `x`, `facebook`, `instagram`, `tiktok`, `bluesky`.

## Supported Platforms

| Platform | Content Style | Media | Hashtags |
|----------|---------------|-------|----------|
| **X** | News/opinion | Optional images | #trending, #news, #tech |
| **Facebook** | Personal narrative | None | #family, #grateful |
| **Instagram** | Visual captions | Always images | #instagood, #photooftheday |
| **TikTok** | Short-form (POV, trends) | Video + sound | #foryoupage, #viral |
| **Bluesky** | Medium-form thoughts | Optional images | #web3, #decentralized |

## Output Format

The function returns a list of post dictionaries:

```json
[
  {
    "post_id": "my_creator_handle_0_1234567890.123",
    "username": "my_creator_handle",
    "platform": "tiktok",
    "created_at": "2026-05-10T14:23:45.123456",
    "content": "POV: living your best life amazing #foryoupage #viral #trending",
    "likes": 3412,
    "shares": 234,
    "comments": 156,
    "video": "ref_video_01.mp4",
    "sound": "ref_sound_01.mp3"
  },
  ...
]
```

Posts are sorted by `created_at` (newest first).

## Example: Generate and Save to JSON

```python
import json
from fake_ugc_generator import generate_fake_ugc

posts = generate_fake_ugc(
    look_back_date="2026-01-01T00:00:00",
    post_limit=50,
    username="influencer_name",
    platform="instagram"
)

with open("generated_posts.json", "w") as f:
    json.dump(posts, f, indent=2)

print(f"Saved {len(posts)} posts to generated_posts.json")
```

## Example: Print Summary

```python
from fake_ugc_generator import generate_fake_ugc

posts = generate_fake_ugc(
    look_back_date="2026-03-01T00:00:00",
    post_limit=10,
    username="test_user",
    platform="x"
)

for post in posts:
    print(f"[{post['created_at']}] {post['content'][:60]}... — {post['likes']} likes")
```

## Reference Media Files

The script reuses a small set of reference media to keep file sizes minimal:

- **Images**: `ref_image_01.jpg`, `ref_image_02.jpg`, `ref_image_03.jpg`
- **Videos**: `ref_video_01.mp4`, `ref_video_02.mp4`
- **Sounds**: `ref_sound_01.mp3`, `ref_sound_02.mp3`

These placeholder files should be placed in the same directory as the script. The generator cycles through them, so post 0 gets image[0], post 3 gets image[0], post 6 gets image[0], etc.

## Customization

Edit the following dictionaries in `fake_ugc_generator.py` to customize behavior:

- `PLATFORM_HASHTAGS`: Hashtag pools per platform
- `CONTENT_TEMPLATES`: Content templates per platform
- `EMOTIONS` and `TOPICS`: Word pools for placeholder filling
- Engagement metrics (likes, shares, comments ranges)

## Testing Use Cases

1. **Mock API responses**: Generate test data without calling real APIs.
2. **Load testing**: Create thousands of posts for performance testing.
3. **UI mockups**: Populate dashboards with realistic content for screenshots.
4. **Training datasets**: Generate labeled data for ML training (with synthetic labels).
5. **Demo environments**: Show stakeholders platform-specific content examples.

## Limitations

- Reference media files are **placeholders**. Replace with real sample images/videos as needed.
- Generates only **top-level posts** (no comments or replies).
- All posts use the same **engagement range**. Modify the script for influencer vs. regular user profiles.
- **No follower data** or user interaction simulation.
- **Single username per call**. Loop over usernames for batch generation.

## Requirements

- Python 3.7+
- No external dependencies (uses only `json`, `random`, `datetime`, `os`)

## Run from Command Line

```powershell
python C:\Users\quant\Desktop\fake_ugc_generator.py
```

This runs the example in the `if __name__ == "__main__"` block and outputs generated posts to `Desktop/generated_ugc.json`.
