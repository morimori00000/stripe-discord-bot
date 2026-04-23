from flask import Flask, request, jsonify
import stripe
import requests
import os

app = Flask(__name__)

stripe.api_key = os.environ.get("mk_1TOBsqAQhfWHGhZLyHl3SBuv")

BOT_TOKEN = os.environ.get("DISCORD_TOKEN")
GUILD_ID = int(os.environ.get("GUILD_ID"))
ROLE_ID = int(os.environ.get("ROLE_ID"))

def add_role(user_id):
    url = f"https://discord.com/api/v10/guilds/{GUILD_ID}/members/{user_id}/roles/{ROLE_ID}"
    headers = {"Authorization": f"Bot {BOT_TOKEN}"}
    requests.put(url, headers=headers)

@app.route("/webhook", methods=["POST"])
def webhook():
    event = stripe.Event.construct_from(request.json, stripe.api_key)

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        discord_id = session["metadata"].get("discord_id")

        if discord_id:
            add_role(discord_id)

    return "", 200

@app.route("/")
def home():
    return "OK"

app.run(host="0.0.0.0", port=10000)