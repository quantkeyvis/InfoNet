"""
Fake UGC Generator - Enhanced Edition
======================================

Generates highly realistic, platform-specific fake user-generated content
with sophisticated content generation influenced by platform norms, user behavior,
and temporal trends.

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


# ============================================================================
# PLATFORM-SPECIFIC CONTENT GENERATORS
# ============================================================================

class TwitterContentGenerator:
    """X/Twitter content emphasizes news, opinions, hot takes, and rapid reactions."""
    
    topics = ["AI", "tech", "politics", "crypto", "climate", "startup life", "product launch", "bug fix", "API", "database"]
    
    templates = [
        "hot take: {topic} is {opinion}",
        "just saw this: {topic}. thoughts?",
        "unpopular opinion: {topic} {opinion}",
        "breaking: {topic} {verb} {emotion}",
        "{opinion} take on {topic}",
        "why is nobody talking about {topic}?",
        "me reading about {topic}: {emoji_reaction}",
        "{topic} is wild right now. {emotion} + {opinion}",
        "wait so {topic}... {opinion}?",
        "the {topic} discourse is absolutely {opinion}",
    ]
    
    opinions = ["overrated", "underrated", "broken", "actually good", "terrible", "genius", "needs fixing"]
    verbs = ["just happened", "broke the internet", "is trending", "is wild", "caught my attention"]
    emotions = ["shocked", "devastated", "thrilled", "confused", "angry", "amazed"]
    emoji_reactions = ["😂", "🤯", "😱", "🔥", "💀", "🚀"]
    
    hashtags = ["#news", "#tech", "#AI", "#startup", "#crypto", "#web3", "#coding", "#VC", "#trending", "#break"]
    
    @staticmethod
    def generate(username: str) -> str:
        topic = random.choice(TwitterContentGenerator.topics)
        template = random.choice(TwitterContentGenerator.templates)
        opinion = random.choice(TwitterContentGenerator.opinions)
        verb = random.choice(TwitterContentGenerator.verbs)
        emotion = random.choice(TwitterContentGenerator.emotions)
        emoji = random.choice(TwitterContentGenerator.emoji_reactions)
        
        content = template.format(
            topic=topic,
            opinion=opinion,
            verb=verb,
            emotion=emotion,
            emoji_reaction=emoji
        )
        
        # Add 2-4 hashtags
        tags = random.sample(TwitterContentGenerator.hashtags, k=random.randint(2, 4))
        return f"{content} {' '.join(tags)}"


class FacebookContentGenerator:
    """Facebook content emphasizes personal milestones, family, memories, and nostalgia."""
    
    milestones = ["birthday", "anniversary", "graduation", "promotion", "wedding", "vacation", "new job", "new apartment"]
    feelings = ["blessed", "grateful", "thankful", "proud", "overwhelmed", "emotional", "celebrating"]
    family_refs = ["with the family", "with loved ones", "with my best friends", "with my crew", "with the squad"]
    
    templates = [
        "can't believe it's been {time} since {milestone}! {emotion} ❤️",
        "today marks {time} of {milestone}. {emotion} for {ref}",
        "{emotion} for this {milestone}. {ref} made it special 💕",
        "what a journey! {milestone} {time} ago and still going strong",
        "thankful for {ref} and this {milestone}. {emotion} ❤️",
        "memories like these are why i'm so {emotion} {ref}",
        "happy {milestone} to me! here's to another year {ref}",
        "{emotion} to share this moment: {milestone} {ref}",
        "can you believe {time} has passed since {milestone}? {emotion}",
        "feeling {emotion} about {milestone}. blessed to have {ref}",
    ]
    
    time_refs = ["today", "one year", "five years", "a decade", "this day", "this moment"]
    
    @staticmethod
    def generate(username: str) -> str:
        milestone = random.choice(FacebookContentGenerator.milestones)
        feeling = random.choice(FacebookContentGenerator.feelings)
        ref = random.choice(FacebookContentGenerator.family_refs)
        time_ref = random.choice(FacebookContentGenerator.time_refs)
        template = random.choice(FacebookContentGenerator.templates)
        
        content = template.format(
            milestone=milestone,
            feeling=feeling,
            ref=ref,
            time_ref=time_ref,
            emotion=feeling
        )
        
        return content


class InstagramContentGenerator:
    """Instagram content emphasizes aesthetics, lifestyle, moments, and visual storytelling."""
    
    aesthetics = ["golden hour", "blue hour", "sunset vibes", "nature shots", "urban exploration", "candid moments", "close-up details", "symmetry"]
    moods = ["serene", "vibrant", "moody", "bright", "peaceful", "energetic", "dreamy", "adventurous"]
    activities = ["exploring", "creating", "reflecting", "wandering", "discovering", "capturing", "savoring", "living"]
    
    templates = [
        "{aesthetic} 🌅 {mood} {activity} mode",
        "just a {mood} {aesthetic} with {activity} on my mind",
        "{activity} these {mood} moments 📸",
        "when {aesthetic} meets {activity}... pure magic ✨",
        "{mood} and {activity}. that's it. that's the {aesthetic} post 🖼️",
        "found this {mood} {aesthetic}. {activity} my favorite part of the day",
        "{aesthetic} {activity} = this photo 📷",
        "these are the moments i {activity}. feels {mood} 🌿",
        "life lately: {aesthetic}, {mood}, and always {activity}",
        "sunset {activity}: {aesthetic} edition. {mood} vibes only ✨",
    ]
    
    hashtags = ["#instagood", "#photooftheday", "#instamoment", "#aesthetic", "#vibes", "#creator", "#visualstorytelling", "#moments", "#lifesyle", "#create"]
    
    @staticmethod
    def generate(username: str) -> str:
        aesthetic = random.choice(InstagramContentGenerator.aesthetics)
        mood = random.choice(InstagramContentGenerator.moods)
        activity = random.choice(InstagramContentGenerator.activities)
        template = random.choice(InstagramContentGenerator.templates)
        
        content = template.format(
            aesthetic=aesthetic,
            mood=mood,
            activity=activity
        )
        
        # Add 4-6 Instagram hashtags
        tags = random.sample(InstagramContentGenerator.hashtags, k=random.randint(4, 6))
        return f"{content} {' '.join(tags)}"


class TikTokContentGenerator:
    """TikTok content emphasizes trends, POV, humor, relatability, and viral formats."""
    
    pov_scenarios = ["when you", "me when", "POV: you", "if you were", "watching me", "literally everyone", "your crush"]
    trends = ["crying", "laughing", "screaming", "pretending", "doing this", "trying this", "rating this", "reacting to this"]
    humor_types = ["awkward", "relatable", "chaotic", "unhinged", "cursed", "blessed", "confused", "traumatized"]
    
    templates = [
        "{pov} {trend} 💀",
        "{pov} {trend_type} {trend}",
        "not me {trend} 😭",
        "the way i {trend}... 💀💀💀",
        "{humor} energy {trend}",
        "{pov} and {trend}",
        "when {trend}: {humor} edition",
        "nobody: {pov} {trend}ing",
        "{trend}ing and {humor} about it 😩",
        "tell me why i {trend} like this 💀",
    ]
    
    hashtags = ["#foryoupage", "#fyp", "#viral", "#trending", "#relatable", "#funny", "#humor", "#creator", "#tiktokcreator", "#vibes"]
    
    @staticmethod
    def generate(username: str) -> str:
        pov = random.choice(TikTokContentGenerator.pov_scenarios)
        trend = random.choice(TikTokContentGenerator.trends)
        humor = random.choice(TikTokContentGenerator.humor_types)
        template = random.choice(TikTokContentGenerator.templates)
        
        content = template.format(
            pov=pov,
            trend=trend,
            trend_type=trend,
            humor=humor
        )
        
        # Add 3-5 TikTok hashtags
        tags = random.sample(TikTokContentGenerator.hashtags, k=random.randint(3, 5))
        return f"{content} {' '.join(tags)}"


class BlueskyContentGenerator:
    """Bluesky content emphasizes thoughtful discourse, decentralization, and open web values."""
    
    topics = ["decentralization", "open web", "protocol design", "user ownership", "data sovereignty", "social media", "content moderation", "interoperability"]
    stances = ["actually good", "underrated", "misunderstood", "the future", "the way", "what we need", "the solution"]
    
    templates = [
        "thoughts on {topic}: {stance}",
        "{topic} is {stance}. here's why:",
        "why {topic} matters (and why {stance})",
        "hot take: {topic} is {stance}. fight me.",
        "the more i think about {topic}, the more i realize {stance}",
        "{topic} is {stance}. period.",
        "unpopular opinion: {topic} is actually {stance}",
        "just realized: {topic} is {stance}",
        "the future of social media is {topic}. {stance}.",
        "can we talk about {topic}? because it's {stance}",
    ]
    
    hashtags = ["#decentralization", "#web3", "#protocol", "#bluesky", "#openinternet", "#nostr", "#indieweb", "#community", "#discourse", "#future"]
    
    @staticmethod
    def generate(username: str) -> str:
        topic = random.choice(BlueskyContentGenerator.topics)
        stance = random.choice(BlueskyContentGenerator.stances)
        template = random.choice(BlueskyContentGenerator.templates)
        
        content = template.format(
            topic=topic,
            stance=stance
        )
        
        # Add 2-4 Bluesky hashtags
        tags = random.sample(BlueskyContentGenerator.hashtags, k=random.randint(2, 4))
        return f"{content} {' '.join(tags)}"


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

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


def get_media_for_index(index: int, media_type: str) -> Optional[str]:
    """Get a reference media filename for the given index, cycling through available media."""
    reference_media = {
        "images": ["ref_image_01.jpg", "ref_image_02.jpg", "ref_image_03.jpg"],
        "videos": ["ref_video_01.mp4", "ref_video_02.mp4"],
        "sounds": ["ref_sound_01.mp3", "ref_sound_02.mp3"],
    }
    
    media_list = reference_media.get(media_type, [])
    if not media_list:
        return None
    return media_list[index % len(media_list)]


def get_engagement_metrics(platform: str) -> Dict[str, int]:
    """Generate platform-specific engagement metrics (different platforms have different engagement patterns)."""
    if platform == "x":
        return {
            "likes": random.randint(10, 3000),
            "retweets": random.randint(5, 1000),
            "replies": random.randint(2, 500),
        }
    elif platform == "facebook":
        return {
            "likes": random.randint(20, 2000),
            "shares": random.randint(5, 300),
            "comments": random.randint(5, 200),
        }
    elif platform == "instagram":
        return {
            "likes": random.randint(50, 10000),
            "comments": random.randint(5, 800),
            "saves": random.randint(2, 500),
        }
    elif platform == "tiktok":
        return {
            "likes": random.randint(100, 50000),
            "shares": random.randint(10, 5000),
            "comments": random.randint(10, 2000),
            "bookmarks": random.randint(5, 1000),
        }
    elif platform == "bluesky":
        return {
            "likes": random.randint(5, 500),
            "reposts": random.randint(2, 200),
            "replies": random.randint(1, 100),
        }
    return {}


# ============================================================================
# MAIN CONTENT GENERATION
# ============================================================================

def generate_fake_post(username: str, platform: str, post_index: int, post_date: datetime) -> Dict[str, Any]:
    """Generate a single platform-specific fake post."""
    
    # Select content generator based on platform
    generators = {
        "x": TwitterContentGenerator,
        "facebook": FacebookContentGenerator,
        "instagram": InstagramContentGenerator,
        "tiktok": TikTokContentGenerator,
        "bluesky": BlueskyContentGenerator,
    }
    
    generator = generators.get(platform.lower())
    if not generator:
        raise ValueError(f"Unsupported platform: {platform}")
    
    # Generate platform-specific content
    content = generator.generate(username)
    
    # Build base post
    post = {
        "post_id": f"{username}_{post_index}_{int(post_date.timestamp())}",
        "username": username,
        "platform": platform,
        "created_at": post_date.isoformat(),
        "content": content,
    }
    
    # Add engagement metrics (platform-specific)
    engagement = get_engagement_metrics(platform)
    post.update(engagement)
    
    # Add media based on platform conventions
    if platform == "instagram":
        post["image"] = get_media_for_index(post_index, "images")
        post["image_alt"] = f"Instagram photo {post_index + 1} by {username}"
    elif platform == "tiktok":
        post["video"] = get_media_for_index(post_index, "videos")
        post["sound"] = get_media_for_index(post_index, "sounds")
        post["video_duration_seconds"] = random.randint(15, 180)
    elif platform == "x":
        if random.choice([True, False, False]):  # Lower probability for X images
            post["image"] = get_media_for_index(post_index, "images")
    elif platform == "bluesky":
        if random.choice([True, False, False]):  # Lower probability for Bluesky images
            post["image"] = get_media_for_index(post_index, "images")
    
    return post


def generate_fake_ugc(
    look_back_date: DateInput,
    post_limit: int=100,
    username: str="None",
    platform: str="bluesky"
) -> List[Dict[str, Any]]:
    """
    Generate a list of realistic platform-specific fake UGC posts.

    Parameters:
        look_back_date: Start date (ISO-8601 string or datetime).
        post_limit: Maximum number of posts to generate.
        username: Username or handle for the creator.
        platform: One of x, facebook, instagram, tiktok, bluesky.

    Returns:
        List of fake post dictionaries with platform-specific content and metadata.
    """
    if platform.lower() not in ["x", "facebook", "instagram", "tiktok", "bluesky"]:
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
    # Example: Generate 15 fake TikTok posts from the past 3 months
    fake_posts = generate_fake_ugc(
        look_back_date="2026-02-25T00:00:00",
        post_limit=15,
        username="content_creator_v2",
        platform="tiktok"
    )

    # Save to JSON file on desktop
    output_file = os.path.join(os.path.expanduser("~"), "Desktop", "generated_ugc.json")
    with open(output_file, "w") as f:
        json.dump(fake_posts, f, indent=2)

    print(f"✓ Generated {len(fake_posts)} fake posts and saved to {output_file}")
    print(f"\nSample post ({fake_posts[0]['platform'].upper()}):")
    print(json.dumps(fake_posts[0], indent=2))
