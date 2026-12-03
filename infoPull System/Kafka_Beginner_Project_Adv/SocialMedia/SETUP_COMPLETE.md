# Fake UGC Generator - Complete Setup

## Files Created

All files have been saved to: `C:\Users\quant\Desktop\`

### Main Script
- **fake_ugc_generator.py** (7.5 KB)
  - Fully commented Python script for generating fake social media content
  - Parameters: `look_back_date`, `post_limit`, `username`, `platform`
  - Generates realistic metadata, dates, content, and engagement metrics
  - Reuses reference media through index cycling

### Documentation
- **fake_ugc_design.md** (5.7 KB)
  - Architecture and design decisions
  - Input parameters and output structure
  - Platform-specific content strategies
  - Media reference system explanation
  - Customization and enhancement ideas

- **fake_ugc_readme.md** (4.7 KB)
  - Quick start guide
  - Parameter descriptions
  - Platform reference table
  - Output format examples
  - Usage examples and testing scenarios
  - File organization overview

### Reference Media Files

#### Images (JPEG placeholders)
- `ref_image_01.jpg` (155 bytes)
- `ref_image_02.jpg` (155 bytes)
- `ref_image_03.jpg` (155 bytes)

#### Videos (MP4 placeholders)
- `ref_video_01.mp4` (49 bytes)
- `ref_video_02.mp4` (49 bytes)

#### Audio (MP3 placeholders)
- `ref_sound_01.mp3` (32 bytes)
- `ref_sound_02.mp3` (32 bytes)

## Quick Start

Run the script from PowerShell:

```powershell
cd C:\Users\quant\Desktop
python fake_ugc_generator.py
```

This generates 10 fake Instagram posts and saves them to `generated_ugc.json`.

## Usage Examples

### Generate TikTok posts
```python
from fake_ugc_generator import generate_fake_ugc

posts = generate_fake_ugc(
    look_back_date="2026-04-25T00:00:00",
    post_limit=50,
    username="viral_creator",
    platform="tiktok"
)
```

### Generate X (Twitter) posts
```python
posts = generate_fake_ugc(
    look_back_date="2026-05-01T00:00:00",
    post_limit=100,
    username="tech_news_bot",
    platform="x"
)
```

### Generate Bluesky posts
```python
posts = generate_fake_ugc(
    look_back_date="2026-02-01T00:00:00",
    post_limit=25,
    username="user.bsky.social",
    platform="bluesky"
)
```

## Supported Platforms

| Platform | Style | Media | Example Username |
|----------|-------|-------|-----------------|
| `x` | News/opinion | Optional images | `tech_journalist` |
| `facebook` | Personal narrative | None | `john_smith` |
| `instagram` | Visual captions | Always images | `travel_blogger` |
| `tiktok` | Short-form trends | Video + sound | `viral_creator` |
| `bluesky` | Medium-form thoughts | Optional images | `user.bsky.social` |

## Output Format

Each generated post includes:
- `post_id`: Unique identifier
- `username`: Creator's username
- `platform`: Target platform
- `created_at`: ISO-8601 timestamp (random within date range)
- `content`: Platform-specific text with hashtags
- `likes`, `shares`, `comments`: Random engagement metrics
- `image`/`video`/`sound`: Reference media filenames (platform-specific)

## Content Features

- **Platform-aware formatting**: Content templates tailored to each platform
- **Random dates**: Posts scattered randomly across the date range
- **Realistic engagement**: Likes (5–5,000), shares (0–500), comments (0–200)
- **Hashtag injection**: Platform-specific hashtags added automatically
- **Media cycling**: Reference media are reused via deterministic index cycling

## Customization

Edit these collections in `fake_ugc_generator.py`:

```python
PLATFORM_HASHTAGS = { ... }      # Change hashtags per platform
CONTENT_TEMPLATES = { ... }      # Change post templates
EMOTIONS = [ ... ]               # Change sentiment words
TOPICS = [ ... ]                 # Change topic words
```

## Technical Notes

- **No external dependencies**: Uses only `json`, `random`, `datetime`, `os`
- **Deterministic media assignment**: Same post index always gets same media
- **Minimal footprint**: Reference media are tiny placeholders (32–155 bytes each)
- **Scalable**: Generate thousands of posts for load testing
- **No API calls**: All generation is local and offline

## File Locations

```
C:\Users\quant\Desktop\
├── fake_ugc_generator.py         ← Main script
├── fake_ugc_design.md            ← Design document
├── fake_ugc_readme.md            ← This file
├── ref_image_01.jpg              ← Reference media
├── ref_image_02.jpg
├── ref_image_03.jpg
├── ref_video_01.mp4
├── ref_video_02.mp4
├── ref_sound_01.mp3
└── ref_sound_02.mp3

(Also includes files from previous UGC Retrieval toolkit)
```

## Next Steps

1. Review `fake_ugc_readme.md` for usage examples
2. Review `fake_ugc_design.md` for architecture details
3. Run `python fake_ugc_generator.py` to test
4. Customize templates and hashtags as needed
5. Integrate into your testing or development pipeline

---

**Generated**: May 25, 2026
**Python Version**: 3.7+
**Dependencies**: None
