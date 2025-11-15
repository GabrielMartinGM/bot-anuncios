import requests
import time
import os

# =============================
# CONFIGURACIÓN
# =============================

DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

YOUTUBE_CHANNEL_ID = "UCj3cR7Zhv8Gp8Hgn97WSi5w"  # Renzo (convertido)
TWITCH_CHANNELS = [
    "abokeito",
    "ivanelmaster"
]

CHECK_INTERVAL = 30  # segundos

# Para evitar spam
last_live_status = {
    "youtube": False,
    "abokeito": False,
    "ivanelmaster": False
}


# =============================
# FUNCIONES
# =============================

def notify_discord(message):
    payload = {"content": f"@everyone\n{message}"}
    requests.post(DISCORD_WEBHOOK_URL, json=payload)


def is_youtube_live(channel_id):
    url = f"https://mixerno.space/api/youtube-channel-live-status?channelId={channel_id}"
    try:
        r = requests.get(url).json()
        return r.get("isLive", False)
    except:
        return False


def is_twitch_live(username):
    url = f"https://decapi.me/twitch/uptime/{username}"
    try:
        text = requests.get(url).text
        return "offline" not in text.lower()
    except:
        return False


# =============================
# LOOP PRINCIPAL
# =============================
print("Bot iniciado. Monitoreando directos...")

while True:
    # ---------- YouTube ----------
    youtube_live = is_youtube_live(YOUTUBE_CHANNEL_ID)
    if youtube_live and not last_live_status["youtube"]:
        last_live_status["youtube"] = True
        notify_discord("🔴 **Renzo está EN VIVO en YouTube!**\nhttps://www.youtube.com/@renzotavaramarinas770/live")

    if not youtube_live:
        last_live_status["youtube"] = False

    # ---------- Twitch ----------
    for channel in TWITCH_CHANNELS:
        twitch_live = is_twitch_live(channel)

        if twitch_live and not last_live_status[channel]:
            last_live_status[channel] = True
            notify_discord(f"🟣 **{channel} está en VIVO en Twitch!**\nhttps://twitch.tv/{channel}")

        if not twitch_live:
            last_live_status[channel] = False

    time.sleep(CHECK_INTERVAL)
