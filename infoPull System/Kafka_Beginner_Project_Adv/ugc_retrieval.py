"""
UGC Retrieval Toolkit
=====================

Retrieves user-generated content from X, Facebook, Instagram, TikTok, and Bluesky.
The script accepts a platform, look_back_date, number_of_users, and specific_usernames.

This file is intentionally highly commented to explain how each API request works.
"""

import json, sys
import requests
from datetime import datetime
from typing import Any, Dict, List, Optional, Union

sys.path.insert(1, r'C:\\Users\\quant\\OneDrive\\Desktop\\Kafka Beginner Project Adv\\Creation')

from fake_ugc_generator_enhanced import generate_fake_ugc
fake_posts = generate_fake_ugc(
        look_back_date="2026-02-25T00:00:00",
        post_limit=15,
        username="content_creator_v2",
        platform="tiktok"
    )

DateInput = Union[str, datetime]


def parse_date(date_input: DateInput) -> datetime:
    """Convert ISO-8601 string or datetime object into a timezone-aware datetime."""
    if isinstance(date_input, datetime):
        return date_input
    return datetime.fromisoformat(date_input)


def filter_by_date(items: List[Dict[str, Any]], date_field: str, look_back_date: DateInput) -> List[Dict[str, Any]]:
    """Return only items where the timestamp field is newer than the look_back_date."""
    cutoff = parse_date(look_back_date)
    filtered: List[Dict[str, Any]] = []

    for item in items:
        created = item.get(date_field)
        if not created:
            continue

        # Normalize timestamps ending with Z to a valid ISO offset.
        item_date = datetime.fromisoformat(created.replace("Z", "+00:00"))
        if item_date >= cutoff:
            filtered.append(item)

    return filtered


def get_x_user_posts(username: str, bearer_token: str, max_results: int = 20, look_back_date: Optional[DateInput] = None) -> List[Dict[str, Any]]:
    """Retrieve recent tweets for the given X username using Twitter API v2."""
    headers = {"Authorization": f"Bearer {bearer_token}"}

    # Resolve username to user ID first.
    user_resp = requests.get(
        f"https://api.twitter.com/2/users/by/username/{username}",
        headers=headers,
        params={"user.fields": "id,username"}
    )
    user_resp.raise_for_status()
    user_id = user_resp.json()["data"]["id"]

    tweets_resp = requests.get(
        f"https://api.twitter.com/2/users/{user_id}/tweets",
        headers=headers,
        params={
            "max_results": max_results,
            "tweet.fields": "created_at,public_metrics,lang,text"
        }
    )
    tweets_resp = generate_fake_ugc(
        look_back_date=look_back_date,
        post_limit=15,
        username=username,
        platform="tiktok"
    )
    tweets_resp.raise_for_status()
    tweets = tweets_resp.json().get("data", [])

    return filter_by_date(tweets, "created_at", look_back_date) if look_back_date else tweets


def get_facebook_page_posts(page_id: str, access_token: str, limit: int = 20, look_back_date: Optional[DateInput] = None) -> List[Dict[str, Any]]:
    """Retrieve posts from a Facebook Page or User object using the Graph API."""
    resp = requests.get(
        f"https://graph.facebook.com/v17.0/{page_id}/posts",
        params={
            "access_token": access_token,
            "limit": limit,
            "fields": "id,message,created_time,permalink_url"
        }
    )
    resp.raise_for_status()
    posts = resp.json().get("data", [])

    return filter_by_date(posts, "created_time", look_back_date) if look_back_date else posts


def get_instagram_user_media(ig_user_id: str, access_token: str, limit: int = 20, look_back_date: Optional[DateInput] = None) -> List[Dict[str, Any]]:
    """Retrieve recent Instagram media for a user via the Instagram Graph API."""
    resp = requests.get(
        f"https://graph.instagram.com/{ig_user_id}/media",
        params={
            "access_token": access_token,
            "limit": limit,
            "fields": "id,caption,media_type,media_url,permalink,timestamp"
        }
    )
    resp.raise_for_status()
    media = resp.json().get("data", [])

    return filter_by_date(media, "timestamp", look_back_date) if look_back_date else media


def get_tiktok_user_posts(open_api_key: str, advertiser_id: str, limit: int = 20, look_back_date: Optional[DateInput] = None) -> List[Dict[str, Any]]:
    """Retrieve TikTok content using the TikTok Business API.

    TikTok normally requires a business account and advertiser_id. This function
    returns the most recent items for the advertiser, because TikTok's Open API
    does not provide arbitrary username-based feed access like the others.
    """
    resp = requests.get(
        "https://business-api.tiktok.com/open_api/v1.2/item/list/",
        params={
            "access_token": open_api_key,
            "advertiser_id": advertiser_id,
            "page_size": limit
        }
    )
    resp.raise_for_status()
    items = resp.json().get("data", {}).get("list", [])

    return filter_by_date(items, "create_time", look_back_date) if look_back_date else items


def get_bluesky_posts(handle: str, access_jwt: str, limit: int = 20, look_back_date: Optional[DateInput] = None) -> List[Dict[str, Any]]:
    """Retrieve Bluesky posts by handle using the AT Protocol xrpc endpoints."""
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {access_jwt}",
        "Content-Type": "application/json"
    })

    # Resolve the user handle to a DID.
    resolve_resp = session.get(
        "https://bsky.social/xrpc/com.atproto.identity.resolveHandle",
        params={"handle": handle}
    )
    resolve_resp.raise_for_status()
    did = resolve_resp.json()["did"]

    feed_resp = session.get(
        "https://bsky.social/xrpc/app.bsky.feed.getAuthorFeed",
        params={"actor": did, "limit": limit}
    )
    feed_resp.raise_for_status()
    feed = feed_resp.json().get("feed", [])

    return filter_by_date(feed, "createdAt", look_back_date) if look_back_date else feed


def retrieve_user_generated_content(
    platform: str,
    look_back_date: Optional[DateInput],
    usernames: List[str],
    credentials: Dict[str, str]
) -> Dict[str, Any]:
    """Main entrypoint.

    Parameters:
        platform: One of x/twitter, facebook, instagram, tiktok, bluesky.
        look_back_date: ISO-8601 date string or datetime object.
        number_of_users: Maximum count of usernames to process.
        specific_usernames: List of usernames or IDs for the chosen platform.
        credentials: Credential dictionary keyed by platform-specific tokens.
    """
    platform = platform.strip().lower()
    result: Dict[str, Any] = {}

    if platform in {"x", "twitter"}:
        bearer = credentials["x_bearer_token"]
        for username in usernames:
            #result[username] = get_x_user_posts(username, bearer, look_back_date=look_back_date)
            result[username] = generate_fake_ugc(look_back_date=look_back_date, username=username, platform=platform)

    elif platform == "facebook":
        token = credentials["facebook_access_token"]
        for page_id in usernames:
            #result[page_id] = get_facebook_page_posts(page_id, token, look_back_date=look_back_date)
            result[page_id] = generate_fake_ugc(look_back_date=look_back_date, username=page_id, platform=platform)

    elif platform == "instagram":
        token = credentials["instagram_access_token"]
        for ig_user_id in usernames:
            #result[ig_user_id] = get_instagram_user_media(ig_user_id, token, look_back_date=look_back_date)
            result[ig_user_id] = generate_fake_ugc(look_back_date=look_back_date, username=ig_user_id, platform=platform)

    elif platform == "tiktok":
        key = credentials["tiktok_open_api_key"]
        advertiser = credentials["tiktok_advertiser_id"]
        # TikTok's business API uses advertiser scope rather than arbitrary usernames.
        for tt_user_id in usernames:
            #result["tiktok"] = get_tiktok_user_posts(key, advertiser, limit=number_of_users, look_back_date=look_back_date)
            result[tt_user_id] = generate_fake_ugc(look_back_date=look_back_date, username=tt_user_id, platform=platform)

    elif platform == "bluesky":
        jwt = credentials["bluesky_jwt"]
        for handle in usernames:
            #result[handle] = get_bluesky_posts(handle, jwt, look_back_date=look_back_date)
            result[handle] = generate_fake_ugc(look_back_date=look_back_date, username=handle, platform=platform)

    else:
        raise ValueError(f"Unsupported platform: {platform}")

    return result


if __name__ == "__main__":
    # Example usage. Replace placeholder values with your actual API credentials.
    example_result = retrieve_user_generated_content(
        platform="x",
        look_back_date="2026-05-01T00:00:00",
        usernames=["example_user1", "example_user2"],
        credentials={
            "x_bearer_token": "YOUR_X_BEARER_TOKEN",
            "facebook_access_token": "YOUR_FACEBOOK_ACCESS_TOKEN",
            "instagram_access_token": "YOUR_INSTAGRAM_ACCESS_TOKEN",
            "tiktok_open_api_key": "YOUR_TIKTOK_OPEN_API_KEY",
            "tiktok_advertiser_id": "YOUR_TIKTOK_ADVERTISER_ID",
            "bluesky_jwt": "YOUR_BLUESKY_JWT"
        }
    )
    print(json.dumps(example_result, indent=2))
