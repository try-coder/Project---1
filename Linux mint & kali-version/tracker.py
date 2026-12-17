import os, time, json, socket, platform, subprocess, re, datetime
import urllib.request, urllib.parse

BOT_TAKEN = os.environ.get("9109440385:AAE-UNoDAz8K76bNHrZDjkzKgLEZnzf_mMU")
CHAT_ID = os.environ.get("8037798660")
INTERVAL = int(os.environ.get("TRACKER_INTERVAL", "1800"))
HALF_WINDOW = int(os.environ.get("TRACKER_HALF", "15"))

