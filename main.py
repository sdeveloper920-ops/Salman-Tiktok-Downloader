import os
import re
import requests

TELEGRAM_API = "https://api.telegram.org/bot{}/{}"
TIKWM_API = "https://www.tikwm.com/api/"

def telegram(method, payload):
    token = os.environ["BOT_TOKEN"]
    response = requests.post(
        TELEGRAM_API.format(token, method),
        json=payload,
        timeout=25,
    )
    response.raise_for_status()
    data = response.json()
    if not data.get("ok"):
        raise RuntimeError(data.get("description", "Telegram API error"))
    return data.get("result")

def send_text(chat_id, text, reply_to=None):
    payload = {"chat_id": chat_id, "text": text}
    if reply_to:
        payload["reply_to_message_id"] = reply_to
    return telegram("sendMessage", payload)

def is_tiktok_url(value):
    return bool(re.match(
        r"^https?://(?:www\.|vm\.|vt\.)?tiktok\.com/",
        value.strip(),
        re.IGNORECASE
    ))

def get_video_url(tiktok_url):
    # TikWM is an unofficial third-party service; its API may change.
    response = requests.post(
        TIKWM_API,
        data={"url": tiktok_url, "hd": 1},
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=25,
    )
    response.raise_for_status()
    result = response.json()
    if result.get("code") != 0:
        raise RuntimeError(result.get("msg", "Could not process this TikTok link"))
    data = result.get("data") or {}
    return data.get("hdplay") or data.get("play")

def handle_update(update):
    message = update.get("message") or update.get("edited_message")
    if not message:
        return

    chat_id = message["chat"]["id"]
    text = (message.get("text") or "").strip()
    message_id = message.get("message_id")

    if text.startswith("/start"):
        send_text(
            chat_id,
            "👋 Welcome to SALMAN TIKTOK DOWNLOADER!\n\n"
            "Send a public TikTok video link and I’ll try to fetch it for you.\n\n"
            "Commands:\n/start - Start bot\n/help - How to use",
            message_id,
        )
        return

    if text.startswith("/help"):
        send_text(
            chat_id,
            "📥 How to use:\n"
            "1. Copy a public TikTok video link.\n"
            "2. Send the link here.\n"
            "3. Wait while the bot processes it.\n\n"
            "Only download or share videos you own or have permission to use. "
            "Private, unavailable, or restricted videos may not work.",
            message_id,
        )
        return

    if not is_tiktok_url(text):
        send_text(chat_id, "❌ Please send a valid public TikTok video link.", message_id)
        return

    send_text(chat_id, "⏳ Processing your TikTok link. Please wait...", message_id)

    try:
        video_url = get_video_url(text)
        if not video_url:
            raise RuntimeError("No downloadable video was returned.")
        telegram("sendVideo", {
            "chat_id": chat_id,
            "video": video_url,
            "caption": "✅ Video fetched. Please respect the creator’s rights.",
        })
    except Exception as exc:
        # Keep the user-facing error short; details stay in Vercel logs.
        print("Download error:", repr(exc))
        send_text(
            chat_id,
            "⚠️ Sorry, I couldn't fetch this video.\n"
            "The link may be private, unavailable, unsupported, or the service may be busy. "
            "Please try again later.",
        )
