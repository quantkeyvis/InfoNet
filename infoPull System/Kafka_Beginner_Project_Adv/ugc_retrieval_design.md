# UGC Retrieval Design Document

## Overview
This design document describes the architecture and behavior of the UGC retrieval toolkit.
The toolkit supports retrieving user-generated content from the following platforms:

- X (formerly Twitter)
- Facebook
- Instagram
- TikTok
- Bluesky

The primary user-facing function is `retrieve_user_generated_content(...)`.

## Input Parameters

- `platform`: The target platform.
  - Supported values: `x`, `twitter`, `facebook`, `instagram`, `tiktok`, `bluesky`.
- `look_back_date`: ISO-8601 date string or datetime object used to filter returned posts.
- `number_of_users`: Maximum number of usernames to process.
- `specific_usernames`: List of usernames, page IDs, or handles depending on the platform.
- `credentials`: Dictionary containing platform-specific authentication values.

## Data Flow

1. The tool validates the `platform` string.
2. It slices `specific_usernames` to `number_of_users`.
3. It dispatches to the platform-specific helper:
   - `get_x_user_posts`
   - `get_facebook_page_posts`
   - `get_instagram_user_media`
   - `get_tiktok_user_posts`
   - `get_bluesky_posts`
4. Each helper performs an HTTP request using `requests`.
5. The results are filtered by the `look_back_date` field if provided.
6. The response is returned as a dictionary mapping users or handles to content.

## Platform Notes

- **X / Twitter**: Requires a Bearer Token and uses Twitter API v2. The code resolves the username to a user ID, then fetches tweets.
- **Facebook**: Requires a Graph API access token. The tool queries `/{page_id}/posts`.
- **Instagram**: Uses the Instagram Graph API and requires an Instagram user ID and access token.
- **TikTok**: Uses the TikTok Business API. The API is advertiser-scoped, not username-scoped.
- **Bluesky**: Uses AT Protocol xrpc endpoints. It resolves the handle to a DID, then fetches the author feed.

## Filtering Strategy

- Filter functions are generic and accept the timestamp field name.
- The filter compares each item timestamp to `look_back_date`.
- Timestamp normalization handles `Z` suffix by converting it to `+00:00`.

## Authentication Requirements

| Platform   | Credential Key | Comments |
|-----------|----------------|----------|
| X         | `x_bearer_token` | Bearer Token for Twitter API v2 |
| Facebook  | `facebook_access_token` | Graph API token |
| Instagram | `instagram_access_token` | Instagram Graph API token |
| TikTok    | `tiktok_open_api_key` | Open API token for business API |
| TikTok    | `tiktok_advertiser_id` | Advertiser account ID |
| Bluesky   | `bluesky_jwt` | JWT used for xrpc requests |

## Extension Ideas

- Add retry logic for transient network failures.
- Add pagination support where APIs return cursors.
- Add a configuration file for credentials and platform mapping.
- Use an OAuth flow for Facebook/Instagram login rather than static tokens.

## Usage Example

```python
from ugc_retrieval import retrieve_user_generated_content

content = retrieve_user_generated_content(
    platform="bluesky",
    look_back_date="2026-05-01T00:00:00",
    number_of_users=3,
    specific_usernames=["example.bsky.social"],
    credentials={
        "bluesky_jwt": "YOUR_BLUESKY_JWT"
    }
)
```

## Limitations

- This code does not implement full error recovery or backoff.
- TikTok support is generic and may require API updates for your account.
- Network requests may fail if platform API versions change.
