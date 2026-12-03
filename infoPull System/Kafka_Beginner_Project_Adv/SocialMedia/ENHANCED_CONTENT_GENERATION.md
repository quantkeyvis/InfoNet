# Enhanced Platform-Specific Content Generation

## Overview

The enhanced fake UGC generator now features highly sophisticated, platform-specific content generation that accurately mimics how real users post on each platform. Each platform has its own content generator class with unique vocabulary, templates, styles, and engagement patterns.

## Platform-Specific Content Strategies

### X (Twitter)
**Style**: Fast-paced, opinion-driven, hot takes, rapid reactions

**Content Characteristics**:
- Emphasis on current events, tech news, and trending topics
- Strong opinions with reactions ("overrated", "underrated", "genius")
- Shorter, punchy sentences
- Heavy use of emojis (😂, 🤯, 🔥, 💀, 🚀)
- Mix of statements, questions, and commentary

**Example Topics**: AI, tech, politics, crypto, climate, startup life, product launches

**Example Templates**:
- "hot take: {topic} is {opinion}"
- "why is nobody talking about {topic}?"
- "me reading about {topic}: {emoji_reaction}"
- "breaking: {topic} {verb} {emotion}"

**Engagement Pattern**: 10–3,000 likes | 5–1,000 retweets | 2–500 replies

**Media**: Optional images (30% probability)

---

### Facebook
**Style**: Personal, narrative-driven, milestone-focused, nostalgic

**Content Characteristics**:
- Emphasis on family, relationships, and life milestones
- Emotional language ("blessed", "grateful", "thankful", "proud")
- Longer, more reflective captions
- References to specific people and moments
- Heavy heart emojis ❤️ and celebratory tone

**Example Milestones**: Birthday, anniversary, graduation, promotion, wedding, vacation, new job

**Example Templates**:
- "can't believe it's been {time} since {milestone}! {emotion} ❤️"
- "{emotion} for this {milestone}. {ref} made it special 💕"
- "happy {milestone} to me! here's to another year {ref}"

**Engagement Pattern**: 20–2,000 likes | 5–300 shares | 5–200 comments

**Media**: No media (text-only posts)

---

### Instagram
**Style**: Visual storytelling, aesthetic-focused, mood-driven, lifestyle

**Content Characteristics**:
- Emphasis on aesthetics, moods, and activities
- Highly visual language (sunsets, golden hour, symmetry, details)
- Short captions with heavy emoji usage
- Multiple platform-specific hashtags (#instagood, #photooftheday, #aesthetic)
- Aspirational, curated tone

**Example Aesthetics**: Golden hour, blue hour, sunset vibes, urban exploration, candid moments

**Example Moods**: Serene, vibrant, moody, peaceful, energetic, dreamy, adventurous

**Example Activities**: Exploring, creating, reflecting, wandering, discovering, savoring

**Example Templates**:
- "{aesthetic} 🌅 {mood} {activity} mode"
- "when {aesthetic} meets {activity}... pure magic ✨"
- "{mood} and {activity}. that's it. that's the {aesthetic} post 🖼️"

**Engagement Pattern**: 50–10,000 likes | 5–800 comments | 2–500 saves

**Media**: Always includes image

**Hashtags**: 4–6 per post

---

### TikTok
**Style**: Short-form, trend-focused, humor-driven, viral formats

**Content Characteristics**:
- Heavy use of trend formats (POV, "me when", "nobody:", "the way I")
- Humor and relatability emphasized (awkward, chaotic, unhinged, cursed, blessed)
- Rapid-fire, meme-like language
- High emoji usage (💀, 😭, 😩, 🔥)
- Casual, unpolished tone (intentionally chaotic)

**Example POV Formats**: "POV: when you", "me when", "your crush", "literally everyone"

**Example Trends**: Crying, laughing, screaming, pretending, doing this, trying this, rating

**Example Humor Types**: Awkward, relatable, chaotic, unhinged, cursed, blessed, confused

**Example Templates**:
- "{pov} {trend} 💀"
- "not me {trend} 😭"
- "when {trend}: {humor} edition"
- "nobody: {pov} {trend}ing"

**Engagement Pattern**: 100–50,000 likes | 10–5,000 shares | 10–2,000 comments | 5–1,000 bookmarks

**Media**: Always includes video + sound | Video duration: 15–180 seconds

**Hashtags**: 3–5 per post (#foryoupage, #fyp, #viral, #trending, #funny)

---

### Bluesky
**Style**: Thoughtful discourse, decentralization-focused, community-oriented

**Content Characteristics**:
- Emphasis on protocol design, user ownership, data sovereignty
- Longer-form thoughts and discourse
- References to open web and decentralization values
- Community-focused, collaborative tone
- Less commercial, more ideologically driven

**Example Topics**: Decentralization, open web, protocol design, user ownership, interoperability, content moderation

**Example Stances**: "actually good", "underrated", "misunderstood", "the future", "what we need"

**Example Templates**:
- "thoughts on {topic}: {stance}"
- "{topic} is {stance}. here's why:"
- "why {topic} matters (and why {stance})"
- "the more i think about {topic}, the more i realize {stance}"

**Engagement Pattern**: 5–500 likes | 2–200 reposts | 1–100 replies

**Media**: Optional images (30% probability)

**Hashtags**: 2–4 per post

---

## Implementation Details

### Content Generator Classes

Each platform has its own class inheriting the same interface:

```python
class TwitterContentGenerator:
    topics = [...]          # List of relevant topics
    templates = [...]       # Content templates with placeholders
    opinions = [...]        # Vocabulary for opinions/stances
    hashtags = [...]        # Platform-specific hashtags
    
    @staticmethod
    def generate(username: str) -> str:
        # Return fully formatted content string
```

### Engagement Metrics by Platform

Each platform's `get_engagement_metrics()` function returns a dictionary with platform-appropriate metrics:

| Platform | Primary Metric | Secondary Metrics |
|----------|----------------|-------------------|
| X | Likes (10–3,000) | Retweets (5–1,000), Replies (2–500) |
| Facebook | Likes (20–2,000) | Shares (5–300), Comments (5–200) |
| Instagram | Likes (50–10,000) | Comments (5–800), Saves (2–500) |
| TikTok | Likes (100–50,000) | Shares (10–5,000), Comments (10–2,000), Bookmarks (5–1,000) |
| Bluesky | Likes (5–500) | Reposts (2–200), Replies (1–100) |

### Media Assignment by Platform

- **Instagram**: Always includes image
- **TikTok**: Always includes video + sound (15–180 sec duration)
- **X**: Optional image (30% probability)
- **Bluesky**: Optional image (30% probability)
- **Facebook**: No media (text-only)

---

## Content Generation Process

1. **Receive Parameters**: `look_back_date`, `post_limit`, `username`, `platform`
2. **Select Generator**: Choose appropriate content generator class
3. **Generate Content**: 
   - Randomly select template
   - Fill placeholders with random vocabulary
   - Add platform-specific hashtags
4. **Generate Metadata**:
   - Create random timestamp within date range
   - Generate platform-specific engagement metrics
   - Assign media (if applicable)
5. **Sort & Return**: Sort by date (newest first)

---

## Customization Points

Edit these collections within each platform's generator class:

```python
class TikTokContentGenerator:
    pov_scenarios = [...]       # Change POV formats
    trends = [...]              # Change trend vocabulary
    humor_types = [...]         # Change humor styles
    templates = [...]           # Change content templates
    hashtags = [...]            # Change hashtag pool
```

---

## Use Cases

1. **Testing UI/UX**: Populate dashboards with realistic platform-specific content
2. **Load Testing**: Generate thousands of posts for performance testing
3. **ML Training Data**: Create labeled datasets with accurate platform patterns
4. **API Mocking**: Return realistic responses without calling real APIs
5. **Demos & Presentations**: Show stakeholders authentic-looking examples
6. **A/B Testing**: Compare content performance across platforms

---

## Key Features

✓ **Highly Platform-Aware**: Each platform has unique content style, vocabulary, and tone
✓ **Realistic Metrics**: Engagement numbers match platform norms
✓ **Hashtag Integration**: Automatic hashtags per platform conventions
✓ **Media Cycling**: Reuses small reference files efficiently
✓ **Random Dates**: Posts scattered across date range naturally
✓ **No Dependencies**: Uses only Python standard library
✓ **Easily Extensible**: Add new platforms by creating new generator classes

