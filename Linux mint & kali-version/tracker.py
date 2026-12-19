import os, time, json, socket, platform, subprocess, re, datetime
import urllib.request, urllib.parse

BOT_TAKEN = os.environ.get("YOUR_TELEGRAM_BOT_ID_NOT_THE_TARGET'S")
CHAT_ID = os.environ.get("YOUR_TELEGRAM_CHAT_ID_NOT_THE_TARGET")
INTERVAL = int(os.environ.get("TRACKER_INTERVAL", "1800"))
HALF_WINDOW = int(os.environ.get("TRACKER_HALF", "15"))

