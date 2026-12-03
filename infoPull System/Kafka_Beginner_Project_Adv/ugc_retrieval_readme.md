# UGC Retrieval Toolkit

A simple Python toolkit to collect user-generated content from the top 4 social media platforms and Bluesky.

## Files saved to Desktop

- `ugc_retrieval.py`
- `ugc_retrieval_design.md`
- `ugc_retrieval_readme.md`

## What it does

The toolkit:

- Reads the selected `platform`.
- Uses `look_back_date` to filter returned posts.
- Limits processing to `number_of_users`.
- Accepts `specific_usernames` for the target platform.

## How to use

1. Open `ugc_retrieval.py` in your editor.
2. Replace the placeholder credential values in the `if __name__ == "__main__"` block.
3. Run the script with Python 3.11+.

## Example command

```powershell
python C:\Users\quant\Desktop\ugc_retrieval.py
```

## Platform-specific requirements

- **X / Twitter**: bearer token and developer app.
- **Facebook**: Graph API access token.
- **Instagram**: Instagram Graph API user token.
- **TikTok**: TikTok Business API access token and advertiser ID.
- **Bluesky**: JWT for xrpc requests.

## Notes

- The code is intentionally commented for clarity.
- The design document explains architecture, inputs, and extension ideas.
- Modify the script as needed for pagination, error handling, or additional APIs.
