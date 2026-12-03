# Fake UGC Generator - Enhanced Platform-Specific Content

## What's New

The enhanced generator now features **5 independent content generator classes**, one for each platform, with unique:
- **Content templates** tailored to platform norms
- **Vocabulary pools** matching platform language
- **Engagement metrics** reflecting platform behavior
- **Media strategies** appropriate to each platform
- **Hashtag conventions** per platform

## Quick Start

```python
from fake_ugc_generator import generate_fake_ugc

# Generate Instagram posts with realistic visual aesthetic language
posts = generate_fake_ugc(
    look_back_date="2026-04-01T00:00:00",
    post_limit=20,
    username="travel_influencer",
    platform="instagram"
)
```

## Platform Comparison

### X (Twitter)
```
Content: Fast, opinionated, news-driven
Example: "hot take: AI is overrated #tech #AI #startup"
Metrics: 10–3K likes | 5–1K retweets | 2–500 replies
Media: Optional image (30%)
```

### Facebook
```
Content: Personal, emotional, milestone-focused
Example: "can't believe it's been one year since graduation! blessed ❤️"
Metrics: 20–2K likes | 5–300 shares | 5–200 comments
Media: None (text-only)
```

### Instagram
```
Content: Visual, aesthetic, mood-driven
Example: "golden hour 🌅 serene exploring mode #instagood #aesthetic"
Metrics: 50–10K likes | 5–800 comments | 2–500 saves
Media: Always image
```

### TikTok
```
Content: Short-form, humor-driven, trending
Example: "POV: when you trying this 💀 #foryoupage #viral #relatable"
Metrics: 100–50K likes | 10–5K shares | 10–2K comments | 5–1K bookmarks
Media: Always video (15–180 sec) + sound
```

### Bluesky
```
Content: Thoughtful, decentralization-focused
Example: "thoughts on protocol design: actually good. here's why:"
Metrics: 5–500 likes | 2–200 reposts | 1–100 replies
Media: Optional image (30%)
```

## Parameters

```python
generate_fake_ugc(
    look_back_date="2026-02-25T00:00:00",  # ISO-8601 date string
    post_limit=50,                          # Number of posts to generate
    username="content_creator",             # Username/handle
    platform="instagram"                    # x, facebook, instagram, tiktok, or bluesky
)
```

## Output Structure

Each post includes:

```json
{
  "post_id": "travel_influencer_0_1234567890",
  "username": "travel_influencer",
  "platform": "instagram",
  "created_at": "2026-04-15T14:23:45",
  "content": "golden hour 🌅 serene exploring mode #instagood #photooftheday #aesthetic",
  "likes": 3456,
  "comments": 234,
  "saves": 123,
  "image": "ref_image_01.jpg",
  "image_alt": "Instagram photo 0 by travel_influencer"
}
```

Platform-specific fields:
- **X**: `likes`, `retweets`, `replies`
- **Facebook**: `likes`, `shares`, `comments`
- **Instagram**: `likes`, `comments`, `saves`, `image`
- **TikTok**: `likes`, `shares`, `comments`, `bookmarks`, `video`, `sound`, `video_duration_seconds`
- **Bluesky**: `likes`, `reposts`, `replies`

## Usage Examples

### Generate Instagram posts with aesthetic focus
```python
from fake_ugc_generator import generate_fake_ugc

posts = generate_fake_ugc(
    look_back_date="2026-02-01T00:00:00",
    post_limit=30,
    username="photographer",
    platform="instagram"
)

for post in posts:
    print(f"[{post['created_at']}] {post['content']}")
```

### Generate TikTok posts with humor and trends
```python
posts = generate_fake_ugc(
    look_back_date="2026-05-01T00:00:00",
    post_limit=100,
    username="comedy_creator",
    platform="tiktok"
)

# Filter viral-worthy posts
viral = [p for p in posts if p['likes'] > 10000]
print(f"Viral posts: {len(viral)} / {len(posts)}")
```

### Generate Bluesky discourse
```python
posts = generate_fake_ugc(
    look_back_date="2026-03-01T00:00:00",
    post_limit=15,
    username="tech_thinker",
    platform="bluesky"
)

for post in posts:
    print(f"{post['username']}: {post['content']}")
```

### Batch generate across all platforms
```python
from fake_ugc_generator import generate_fake_ugc
import json

all_content = {}

for platform in ["x", "facebook", "instagram", "tiktok", "bluesky"]:
    posts = generate_fake_ugc(
        look_back_date="2026-04-01T00:00:00",
        post_limit=10,
        username=f"user_{platform}",
        platform=platform
    )
    all_content[platform] = posts

with open("all_platforms.json", "w") as f:
    json.dump(all_content, f, indent=2)
```

## Engagement Patterns

### Why different metrics?
Different platforms have different engagement behaviors:

- **TikTok**: Highest reach (100–50K likes) due to algorithmic feed
- **Instagram**: High likes (50–10K) but lower comment rate
- **Facebook**: Moderate engagement, higher share rate
- **X**: Lower like counts but high retweet velocity
- **Bluesky**: Lower absolute numbers reflecting newer user base

All patterns are configurable in `get_engagement_metrics()`.

## Content Customization

Edit vocabulary pools in each generator class:

```python
# In TwitterContentGenerator class:
topics = ["AI", "tech", "politics", "crypto", "startup life"]  # Change topics
opinions = ["overrated", "genius", "broken"]  # Change opinion words
templates = ["hot take: {topic} is {opinion}", ...]  # Change templates
```

## Reference Media Files

The script cycles through minimal placeholder files:

- **Images** (155 bytes each): `ref_image_01.jpg`, `ref_image_02.jpg`, `ref_image_03.jpg`
- **Videos** (49 bytes each): `ref_video_01.mp4`, `ref_video_02.mp4`
- **Sounds** (32 bytes each): `ref_sound_01.mp3`, `ref_sound_02.mp3`

Media assignment is deterministic:
- Post 0 → media[0]
- Post 1 → media[1]
- Post 2 → media[2]
- Post 3 → media[0]  (cycles back)

## Testing Use Cases

1. **UI mockups**: Populate designs with realistic content
2. **Load testing**: Generate 10,000+ posts for performance benchmarks
3. **ML datasets**: Create labeled training data
4. **API mocking**: Return synthetic responses
5. **Stakeholder demos**: Show platform-authentic examples
6. **Quality assurance**: Test content moderation logic

## Requirements

- Python 3.7+
- No external dependencies

## Files Included

- `fake_ugc_generator.py` - Main script
- `ENHANCED_CONTENT_GENERATION.md` - Detailed design doc
- `fake_ugc_readme.md` - Original README
- `sample_*.json` - Example outputs per platform (generated by script)

## Run from Command Line

```powershell
cd C:\Users\quant\Desktop
python fake_ugc_generator.py
```

Generates `generated_ugc.json` with 15 sample TikTok posts.

---

**Enhanced Edition** — May 25, 2026 | Platform-specific content generators for X, Facebook, Instagram, TikTok, and Bluesky
